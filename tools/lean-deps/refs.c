/* refs.c: one streaming pass over a lean4export 3.1 NDJSON export, writing for every declaration the constants
 * its type mentions and the constants its value mentions.
 *
 *     zstd -dc --long=31 Results-solution.ndjson.zst | ./refs OUTDIR [MAX_EXPRS]
 *
 * The export is lines of three kinds, each with a sequential id and defined before anything refers to it: names
 * ("in"), universe levels ("il", ignored) and expressions ("ie"). A declaration ("thm", "def", "opaque", "axiom",
 * "quot", "inductive") points at expression ids. This program keeps one 8-byte word per expression (its shape and
 * two operands) in a file mapped into memory, and at each declaration walks the expressions under its type, then
 * those under its value. Every constant met, and the structure a projection names, is a reference. An "inductive"
 * record gives one declaration per type, constructor and recursor; a recursor's value is its rules' right-hand
 * sides.
 *
 * The export writes a declaration's new expressions just before it, and shares terms between declarations. An
 * expression written before the previous declaration's line (an old one) is summarised the first time a walk
 * meets it: the set of names under it is computed once and, if the term has at least SUMMARY_MIN expressions,
 * kept. Without that, shared terms are walked again under every declaration that holds them. The words of old
 * expressions are never written again, so the system can drop their pages and read them back: the 99.7 GB export
 * has 1.7 billion expressions, 13 GB of words, more than a machine may have free.
 *
 * It writes, in OUTDIR:
 *   n.pre  (u32 per name: the prefix's id)   n.off (u64 per name, plus one: offsets into n.blob)   n.blob
 *   d.name (u32)  d.kind (u8: 0 thm 1 def 2 opaque 3 axiom 4 quot 5 inductive 6 ctor 7 recursor)
 *   d.nt, d.nv (u32: how many references from the type, from the value)
 *   d.size (u32: the expressions the export writes between the previous declaration's line and this one's; for
 *           an "inductive" record, counted on its first declaration)
 *   refs   (u32 name ids, ascending: for each declaration in order, its type's references then its value's)
 *   e.pack: scratch, safe to delete
 * and prints the counts as one line of JSON on stdout: `records` is the number of declaration lines, `declarations`
 * the number of declarations they hold (an "inductive" line holds its types, constructors and recursors). It is not a kernel: it checks nothing but that ids are
 * sequential and in range. Standard C, POSIX mmap.
 */
#include <fcntl.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <sys/mman.h>
#include <unistd.h>

/* an expression's word: shape in the top two bits, then b (31 bits), then a (31 bits).
 *   K_LEAF  a = the constant's name, or 0 for a leaf that names nothing (bvar, sort, a literal)
 *   K_BIN   a, b = expressions (app, lam, forallE)        K_LET  a, b = expressions, and a third in the let table
 *   K_ONE   a = an expression, b = the structure a projection names, or 0 (mdata) */
enum { K_LEAF, K_BIN, K_LET, K_ONE };
#define KIND(w) ((unsigned)((w) >> 62))
#define OP_A(w) ((uint32_t)((w) & 0x7FFFFFFFULL))
#define OP_B(w) ((uint32_t)(((w) >> 31) & 0x7FFFFFFFULL))
static const char *outdir;
static uint64_t max_e = 1900000000ULL, n_e = 0, n_lines = 0;
static uint64_t *ex;
static uint32_t *let_id, *let_body; static size_t n_let = 0, cap_let = 0;
static uint32_t *npre; static uint64_t *noff; static size_t n_n = 1, cap_n = 0;
static FILE *f_blob, *f_dname, *f_dkind, *f_dnt, *f_dnv, *f_dsize, *f_refs;
static uint64_t blob_off = 0, n_decl = 0, n_refs = 0, n_walked = 0;
enum { SUMMARY_MIN = 16 };
typedef struct { uint32_t *stamp, *v; size_t n, cap; } set_t;   /* names met in one walk; stamp is per name */
typedef struct { uint32_t *v; size_t cap; } estack_t;
typedef struct { uint64_t *v; size_t cap, n; } seen_t;          /* old expressions met in one walk: (walk << 32) | id */
static set_t found, inner;        /* of a declaration's walk; of a summary being computed */
static estack_t st_outer, st_inner;
static seen_t seen_outer, seen_inner;
static uint32_t *new_stamp; static size_t cap_new = 0;          /* per new expression: the last walk that met it */
static uint32_t gen = 0;          /* every walk and every summary takes a new number */
static uint64_t first_new = 0;    /* expressions below this were written before the previous declaration */
static uint64_t *s_key; static uint32_t *s_len, *s_stamp; static uint64_t *s_off; static size_t s_cap = 0, s_n = 0;
static uint32_t *pool; static uint64_t pool_n = 0, pool_cap = 0, n_summarised = 0, n_hits = 0;

static char *line = NULL;
static void die(const char *m) {
    fprintf(stderr, "refs: line %llu: %s\n  %.300s\n", (unsigned long long)n_lines, m, line ? line : "");
    exit(1);
}

static void *map_file(const char *name, size_t bytes) {
    char p[4096]; snprintf(p, sizeof p, "%s/%s", outdir, name);
    int fd = open(p, O_RDWR | O_CREAT | O_TRUNC, 0644);
    if (fd < 0 || ftruncate(fd, (off_t)bytes) < 0) { perror(p); exit(1); }
    void *m = mmap(NULL, bytes, PROT_READ | PROT_WRITE, MAP_SHARED, fd, 0);
    if (m == MAP_FAILED) { perror("mmap"); exit(1); }
    close(fd); return m;
}
static FILE *out_file(const char *name) {
    char p[4096]; snprintf(p, sizeof p, "%s/%s", outdir, name);
    FILE *f = fopen(p, "wb"); if (!f) { perror(p); exit(1); }
    setvbuf(f, NULL, _IOFBF, 1 << 22); return f;
}
/* the unsigned integer after `key` in s (key includes its colon), or die */
static uint64_t num_after(const char *s, const char *key) {
    const char *p = strstr(s, key); if (!p) die(key);
    p += strlen(key); uint64_t v = 0;
    if (*p < '0' || *p > '9') die(key);
    while (*p >= '0' && *p <= '9') v = v * 10 + (uint64_t)(*p++ - '0');
    return v;
}
static uint64_t num_at(const char *p) { uint64_t v = 0; while (*p >= '0' && *p <= '9') v = v * 10 + (uint64_t)(*p++ - '0'); return v; }
static uint32_t eid(uint64_t v) { if (v >= n_e) die("expression id not yet defined"); return (uint32_t)v; }

static void add_name(uint32_t pre, const char *b, size_t len) {
    if (n_n + 2 > cap_n) {
        cap_n = cap_n ? cap_n * 2 : 1 << 22;
        npre = realloc(npre, cap_n * 4); noff = realloc(noff, cap_n * 8);
        found.stamp = realloc(found.stamp, cap_n * 4); inner.stamp = realloc(inner.stamp, cap_n * 4);
        if (!npre || !noff || !found.stamp || !inner.stamp) die("out of memory for names");
        memset(found.stamp + n_n, 0, (cap_n - n_n) * 4); memset(inner.stamp + n_n, 0, (cap_n - n_n) * 4);
    }
    if (pre >= n_n) die("name prefix not yet defined");
    npre[n_n] = pre; fwrite(b, 1, len, f_blob); blob_off += len; noff[++n_n] = blob_off;
}
/* a JSON string starting after its opening quote, unescaped in place; returns its length */
static size_t unescape(char *s) {
    char *r = s, *w = s;
    while (*r && *r != '"') {
        if (*r != '\\') { *w++ = *r++; continue; }
        r++;
        switch (*r) {
        case 'n': *w++ = '\n'; r++; break; case 't': *w++ = '\t'; r++; break; case 'r': *w++ = '\r'; r++; break;
        case 'b': *w++ = '\b'; r++; break; case 'f': *w++ = '\f'; r++; break;
        case 'u': {
            unsigned c = (unsigned)strtoul((char[]){r[1], r[2], r[3], r[4], 0}, NULL, 16); r += 5;
            if (c < 0x80) *w++ = (char)c;
            else if (c < 0x800) { *w++ = (char)(0xC0 | (c >> 6)); *w++ = (char)(0x80 | (c & 0x3F)); }
            else { *w++ = (char)(0xE0 | (c >> 12)); *w++ = (char)(0x80 | ((c >> 6) & 0x3F)); *w++ = (char)(0x80 | (c & 0x3F)); }
            break; }
        default: *w++ = *r++;
        }
    }
    return (size_t)(w - s);
}
static uint32_t let_of(uint32_t e) {
    size_t lo = 0, hi = n_let;
    while (lo < hi) { size_t m = (lo + hi) / 2; if (let_id[m] < e) lo = m + 1; else hi = m; }
    if (lo == n_let || let_id[lo] != e) die("let body not found");
    return let_body[lo];
}
static uint32_t next_gen(void) { if (++gen == 0) die("walk numbers exhausted"); return gen; }
static void meet(set_t *s, uint32_t g, uint32_t name) {
    if (!name) return;
    if (name >= n_n) die("name id not yet defined");
    if (s->stamp[name] == g) return;
    s->stamp[name] = g;
    if (s->n == s->cap) { s->cap = s->cap ? s->cap * 2 : 1 << 16; s->v = realloc(s->v, s->cap * 4); if (!s->v) die("out of memory"); }
    s->v[s->n++] = name;
}
/* 1 if the old expression e was already met in walk g, else 0 and it is recorded. Entries of earlier walks count
 * as empty: an entry is put in the first slot of its probe sequence that is not of this walk. */
static int seen_before(seen_t *t, uint32_t g, uint32_t e) {
    if (!t->cap) { t->cap = 1 << 12; t->v = calloc(t->cap, 8); }
    uint64_t key = ((uint64_t)g << 32) | e;
    for (;;) {
        size_t i = ((uint64_t)e * 0x9E3779B97F4A7C15ULL >> 24) & (t->cap - 1);
        while ((t->v[i] >> 32) == g) { if (t->v[i] == key) return 1; i = (i + 1) & (t->cap - 1); }
        if ((t->n + 1) * 2 <= t->cap) { t->v[i] = key; t->n++; return 0; }
        uint64_t *old = t->v; size_t oc = t->cap;              /* grow, keeping this walk's entries */
        t->cap *= 2; t->v = calloc(t->cap, 8); if (!t->v) die("out of memory");
        for (size_t j = 0; j < oc; j++) if ((old[j] >> 32) == g) {
            size_t k = ((old[j] & 0xFFFFFFFFULL) * 0x9E3779B97F4A7C15ULL >> 24) & (t->cap - 1);
            while ((t->v[k] >> 32) == g) k = (k + 1) & (t->cap - 1);
            t->v[k] = old[j];
        }
        free(old);
    }
}
static void push(estack_t *st, size_t *sp, uint32_t e) {
    if (*sp == st->cap) { st->cap = st->cap ? st->cap * 2 : 1 << 16; st->v = realloc(st->v, st->cap * 4); if (!st->v) die("out of memory"); }
    st->v[(*sp)++] = e;
}
/* the kept summaries: an open-addressed table from expression id + 1 to a run of names in pool */
static size_t slot_of(uint32_t e) {
    size_t i = ((uint64_t)e * 0x9E3779B97F4A7C15ULL >> 20) & (s_cap - 1);
    while (s_key[i] && s_key[i] != (uint64_t)e + 1) i = (i + 1) & (s_cap - 1);
    return i;
}
static void grow_table(void) {
    size_t old_cap = s_cap; uint64_t *k = s_key, *o = s_off; uint32_t *l = s_len, *t = s_stamp;
    s_cap = s_cap ? s_cap * 2 : 1 << 20;
    s_key = calloc(s_cap, 8); s_off = malloc(s_cap * 8); s_len = malloc(s_cap * 4); s_stamp = calloc(s_cap, 4);
    if (!s_key || !s_off || !s_len || !s_stamp) die("out of memory for summaries");
    for (size_t i = 0; i < old_cap; i++) if (k[i]) {
        size_t j = slot_of((uint32_t)(k[i] - 1)); s_key[j] = k[i]; s_off[j] = o[i]; s_len[j] = l[i];
    }
    free(k); free(o); free(l); free(t);
}
/* the names under the old expression e, into `inner`; kept if the term is large. Returns its slot, or -1. */
static long summarise(uint32_t root) {
    uint32_t g = next_gen(); size_t sp = 0; uint64_t seen = 0;
    inner.n = 0; seen_inner.n = 0; push(&st_inner, &sp, root);
    while (sp) {
        uint32_t e = st_inner.v[--sp];
        size_t i = slot_of(e);
        if (s_key[i]) {
            if (s_stamp[i] != g) { s_stamp[i] = g; for (uint32_t j = 0; j < s_len[i]; j++) meet(&inner, g, pool[s_off[i] + j]); }
            continue;
        }
        uint64_t w = ex[e];
        if (KIND(w) == K_LEAF) { meet(&inner, g, OP_A(w)); seen++; continue; }
        if (seen_before(&seen_inner, g, e)) continue;
        seen++;
        push(&st_inner, &sp, OP_A(w));
        if (KIND(w) == K_ONE) meet(&inner, g, OP_B(w)); else push(&st_inner, &sp, OP_B(w));
        if (KIND(w) == K_LET) push(&st_inner, &sp, let_of(e));
    }
    n_walked += seen;
    if (seen < SUMMARY_MIN) return -1;
    if ((s_n + 1) * 2 > s_cap) grow_table();
    if (pool_n + inner.n > pool_cap) {
        while (pool_n + inner.n > pool_cap) pool_cap = pool_cap ? pool_cap * 2 : 1 << 24;
        pool = realloc(pool, pool_cap * 4); if (!pool) die("out of memory for summaries");
    }
    size_t i = slot_of(root);
    s_key[i] = (uint64_t)root + 1; s_off[i] = pool_n; s_len[i] = (uint32_t)inner.n; s_stamp[i] = 0; s_n++;
    memcpy(pool + pool_n, inner.v, inner.n * 4); pool_n += inner.n; n_summarised++;
    return (long)i;
}
static int by_id(const void *a, const void *b) { uint32_t x = *(const uint32_t *)a, y = *(const uint32_t *)b; return x < y ? -1 : x > y; }
/* the names under roots[0..n), into `found`, ascending; each new expression is walked once */
static void walk(const uint32_t *roots, size_t n) {
    uint32_t g = next_gen(); size_t sp = 0; uint64_t seen = 0;
    found.n = 0; seen_outer.n = 0;
    if (n_e - first_new > cap_new) {
        cap_new = (n_e - first_new) * 2; free(new_stamp); new_stamp = calloc(cap_new, 4);
        if (!new_stamp) die("out of memory");
    }
    for (size_t i = 0; i < n; i++) push(&st_outer, &sp, roots[i]);
    while (sp) {
        uint32_t e = st_outer.v[--sp];
        if (e < first_new) {                               /* an old term: by its summary, or a leaf */
            size_t i = slot_of(e); long at = s_key[i] ? (long)i : -1;
            if (at < 0) {
                uint64_t w = ex[e];
                if (KIND(w) == K_LEAF) { meet(&found, g, OP_A(w)); continue; }
                if (seen_before(&seen_outer, g, e)) continue;
                at = summarise(e);
                if (at < 0) { for (size_t j = 0; j < inner.n; j++) meet(&found, g, inner.v[j]); continue; }
            }
            if (s_stamp[at] != g) {
                s_stamp[at] = g; n_hits++;
                for (uint32_t j = 0; j < s_len[at]; j++) meet(&found, g, pool[s_off[at] + j]);
            }
            continue;
        }
        if (new_stamp[e - first_new] == g) continue;
        new_stamp[e - first_new] = g; seen++;
        uint64_t w = ex[e];
        if (KIND(w) == K_LEAF) { meet(&found, g, OP_A(w)); continue; }
        push(&st_outer, &sp, OP_A(w));
        if (KIND(w) == K_ONE) meet(&found, g, OP_B(w)); else push(&st_outer, &sp, OP_B(w));
        if (KIND(w) == K_LET) push(&st_outer, &sp, let_of(e));
    }
    n_walked += seen;
    qsort(found.v, found.n, 4, by_id);
}
static uint64_t n_records = 0;    /* declaration lines: an "inductive" record is one, whatever it holds */
static uint64_t credited = 0;     /* expressions already counted on a declaration */
static void decl(uint32_t name, uint8_t kind, const uint32_t *troots, size_t nt, const uint32_t *vroots, size_t nv) {
    if (name >= n_n) die("declaration name not yet defined");
    walk(troots, nt);
    uint32_t a = (uint32_t)found.n; fwrite(found.v, 4, found.n, f_refs);
    uint32_t b = 0;
    if (nv) { walk(vroots, nv); b = (uint32_t)found.n; fwrite(found.v, 4, found.n, f_refs); }
    uint64_t size = n_e - credited; credited = n_e;
    uint32_t s32 = size > 0xFFFFFFFFULL ? 0xFFFFFFFFU : (uint32_t)size;
    fwrite(&name, 4, 1, f_dname); fwrite(&kind, 1, 1, f_dkind); fwrite(&a, 4, 1, f_dnt); fwrite(&b, 4, 1, f_dnv);
    fwrite(&s32, 4, 1, f_dsize);
    n_decl++; n_refs += a + b;
}
/* an "inductive" record: every object directly inside "ctors", "recs" or "types" is one declaration */
static void inductive(const char *s) {
    static uint32_t *rhs; static size_t cap_rhs;
    int depth = 0; uint8_t kind = 0; int in_obj = 0; uint64_t name = 0, type = 0; size_t n_rhs = 0; int has = 0;
    for (const char *p = s; *p; p++) {
        if (*p == '{') { depth++; if (depth == 3) { in_obj = 1; has = 0; n_rhs = 0; } }
        else if (*p == '}') {
            if (depth == 3 && in_obj) {
                if (has != 3) die("inductive member without name and type");
                uint32_t t = eid(type);
                for (size_t i = 0; i < n_rhs; i++) eid(rhs[i]);
                decl((uint32_t)name, kind, &t, 1, rhs, n_rhs); in_obj = 0;
            }
            depth--;
        } else if (*p == '"') {
            const char *q = strchr(p + 1, '"'); if (!q) die("unterminated key");
            size_t len = (size_t)(q - p - 1);
            if (q[1] == ':') {
                if (depth == 2) {
                    if (len == 5 && !memcmp(p + 1, "ctors", 5)) kind = 6;
                    else if (len == 4 && !memcmp(p + 1, "recs", 4)) kind = 7;
                    else if (len == 5 && !memcmp(p + 1, "types", 5)) kind = 5;
                } else if (depth == 3 && len == 4 && !memcmp(p + 1, "name", 4)) { name = num_at(q + 2); has |= 1; }
                else if (depth == 3 && len == 4 && !memcmp(p + 1, "type", 4)) { type = num_at(q + 2); has |= 2; }
                else if (depth == 4 && len == 3 && !memcmp(p + 1, "rhs", 3)) {
                    if (n_rhs == cap_rhs) { cap_rhs = cap_rhs ? cap_rhs * 2 : 64; rhs = realloc(rhs, cap_rhs * 4); }
                    rhs[n_rhs++] = (uint32_t)num_at(q + 2);
                }
            }
            p = q;
        }
    }
}
static void expr(unsigned k, uint64_t a, uint64_t b) {
    if (n_e >= max_e) die("more expressions than MAX_EXPRS; pass a larger second argument (at most 2147483648)");
    if (a >> 31 || b >> 31) die("an id does not fit in 31 bits");
    ex[n_e++] = ((uint64_t)k << 62) | (b << 31) | a;
}

int main(int argc, char **argv) {
    if (argc < 2) { fprintf(stderr, "usage: refs OUTDIR [MAX_EXPRS] < export.ndjson\n"); return 2; }
    outdir = argv[1]; if (argc > 2) max_e = strtoull(argv[2], NULL, 10);
    if (max_e > (1ULL << 31)) { fprintf(stderr, "refs: MAX_EXPRS is at most 2147483648\n"); return 2; }
    ex = map_file("e.pack", max_e * 8);
    f_blob = out_file("n.blob"); f_dname = out_file("d.name"); f_dkind = out_file("d.kind"); f_dnt = out_file("d.nt");
    f_dnv = out_file("d.nv"); f_dsize = out_file("d.size"); f_refs = out_file("refs");
    grow_table();
    add_name(0, "", 0); n_n = 1;                       /* name 0 is the anonymous name */
    size_t cap = 0; ssize_t len;
    while ((len = getline(&line, &cap, stdin)) > 0) {
        n_lines++;
        if ((n_lines & ((1ULL << 26) - 1)) == 0)
            fprintf(stderr, "refs: %llu M lines, %llu M exprs, %llu decls, %llu M refs, %llu M walked, "
                    "%llu summaries of %llu M names\n",
                    (unsigned long long)(n_lines >> 20), (unsigned long long)(n_e >> 20), (unsigned long long)n_decl,
                    (unsigned long long)(n_refs >> 20), (unsigned long long)(n_walked >> 20),
                    (unsigned long long)n_summarised, (unsigned long long)(pool_n >> 20));
        char *s = line; const char *k = s + 2;             /* past {" */
        if (s[0] != '{' || s[1] != '"') die("not an object");
        if (!strncmp(k, "ie\":", 4) || !strncmp(k, "app\"", 4) || !strncmp(k, "bvar\"", 5) || !strncmp(k, "const\"", 6)
            || !strncmp(k, "forallE\"", 8)) {
            uint64_t id; const char *kind;
            if (!strncmp(k, "ie\":", 4)) {                 /* {"ie":N,"kind":...} */
                id = num_at(k + 4); kind = strchr(k + 4, ','); if (!kind) die("expression without a kind"); kind += 2;
            } else {                                       /* {"kind":...,"ie":N} */
                const char *e = s + len - 1; while (e > s && (*e == '\n' || *e == '}')) e--;
                while (e > s && *e >= '0' && *e <= '9') e--;
                if (strncmp(e - 4, "\"ie\":", 5)) die("expression without a trailing id");
                id = num_at(e + 1); kind = k;
            }
            if (id != n_e) die("expression ids out of order");
            if (!strncmp(kind, "app\"", 4)) expr(K_BIN, eid(num_after(kind, "\"fn\":")), eid(num_after(kind, "\"arg\":")));
            else if (!strncmp(kind, "const\"", 6)) expr(K_LEAF, num_after(kind, "\"name\":"), 0);
            else if (!strncmp(kind, "forallE\"", 8) || !strncmp(kind, "lam\"", 4))
                expr(K_BIN, eid(num_after(kind, "\"type\":")), eid(num_after(kind, "\"body\":")));
            else if (!strncmp(kind, "letE\"", 5)) {
                uint32_t body = eid(num_after(kind, "\"body\":"));
                if (n_let == cap_let) { cap_let = cap_let ? cap_let * 2 : 1 << 20; let_id = realloc(let_id, cap_let * 4); let_body = realloc(let_body, cap_let * 4); }
                let_id[n_let] = (uint32_t)n_e; let_body[n_let++] = body;
                expr(K_LET, eid(num_after(kind, "\"type\":")), eid(num_after(kind, "\"value\":")));
            } else if (!strncmp(kind, "proj\"", 5))
                expr(K_ONE, eid(num_after(kind, "\"struct\":")), num_after(kind, "\"typeName\":"));
            else if (!strncmp(kind, "mdata\"", 6)) {       /* the last "expr": the data before it may hold strings */
                const char *p = kind, *last = NULL; while ((p = strstr(p, "\"expr\":"))) { last = p; p += 7; }
                if (!last) die("mdata without expr");
                expr(K_ONE, eid(num_at(last + 7)), 0);
            } else expr(K_LEAF, 0, 0);                     /* bvar, sort, natVal, strVal, and anything else */
        } else if (!strncmp(k, "in\":", 4)) {
            if (num_at(k + 4) != n_n) die("name ids out of order");
            const char *c = strchr(k + 4, ','); if (!c) die("name without a component");
            if (!strncmp(c + 2, "str\"", 4)) {             /* {"in":N,"str":{"pre":P,"str":"..."}} */
                uint64_t pre = num_after(c, "\"pre\":");
                char *v = strstr(c + 6, "\"str\":\""); if (!v) die("string component not found");
                v += 7; add_name((uint32_t)pre, v, unescape(v));
            } else if (!strncmp(c + 2, "num\"", 4)) {      /* {"in":N,"num":{"i":K,"pre":P}} */
                char b[32]; int l = snprintf(b, sizeof b, "%llu", (unsigned long long)num_after(c, "\"i\":"));
                add_name((uint32_t)num_after(c, "\"pre\":"), b, (size_t)l);
            } else die("name of an unknown kind");
        } else if (!strncmp(k, "il\":", 4) || !strncmp(k, "meta\"", 5)) {
        } else if (!strncmp(k, "inductive\"", 10)) { inductive(s); first_new = n_e; n_records++; }
        else {
            uint8_t kind = !strncmp(k, "thm\"", 4) ? 0 : !strncmp(k, "def\"", 4) ? 1 : !strncmp(k, "opaque\"", 7) ? 2
                         : !strncmp(k, "axiom\"", 6) ? 3 : !strncmp(k, "quot\"", 5) ? 4 : 255;
            if (kind == 255) die("a line of an unknown kind");
            uint32_t t = eid(num_after(k, "\"type\":")), v = 0;
            if (kind <= 2) v = eid(num_after(k, "\"value\":"));
            decl((uint32_t)num_after(k, "\"name\":"), kind, &t, 1, &v, kind <= 2 ? 1 : 0);
            first_new = n_e; n_records++;
        }
    }
    char p[4096]; snprintf(p, sizeof p, "%s/n.pre", outdir); FILE *f = fopen(p, "wb"); fwrite(npre, 4, n_n, f); fclose(f);
    snprintf(p, sizeof p, "%s/n.off", outdir); f = fopen(p, "wb"); fwrite(noff, 8, n_n + 1, f); fclose(f);
    fclose(f_blob); fclose(f_dname); fclose(f_dkind); fclose(f_dnt); fclose(f_dnv); fclose(f_dsize); fclose(f_refs);
    printf("{\"lines\": %llu, \"names\": %llu, \"expressions\": %llu, \"records\": %llu, \"declarations\": %llu, \"references\": %llu, "
           "\"expressions_walked\": %llu, \"summaries\": %llu}\n", (unsigned long long)n_lines, (unsigned long long)(n_n - 1),
           (unsigned long long)n_e, (unsigned long long)n_records, (unsigned long long)n_decl, (unsigned long long)n_refs,
           (unsigned long long)n_walked, (unsigned long long)n_summarised);
    return 0;
}
