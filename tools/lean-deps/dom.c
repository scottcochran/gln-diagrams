/* dom.c: the dominator tree of what lies under one declaration, in the reference graph refs.c wrote.
 *
 *     ./dom INDEX ROOT OUT
 *
 * INDEX is refs.c's output directory, ROOT the number of a declaration (its position in d.name), OUT a file of one
 * u32 per declaration: the declaration's immediate dominator, itself for ROOT, 0xFFFFFFFF if ROOT does not reach
 * it. A dominates B if every chain of references from ROOT to B passes through A; the immediate dominator is the
 * nearest such A. References of both kinds (statement and proof) are followed. The algorithm is Cooper, Harvey
 * and Kennedy's, over a reverse postorder of a depth-first search. Standard C.
 */
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static void *slurp(const char *dir, const char *name, size_t width, size_t *n) {
    char p[4096]; snprintf(p, sizeof p, "%s/%s", dir, name);
    FILE *f = fopen(p, "rb"); if (!f) { perror(p); exit(1); }
    fseek(f, 0, SEEK_END); long long sz = ftello(f); fseek(f, 0, SEEK_SET);
    void *b = malloc((size_t)sz ? (size_t)sz : 1); if (!b || fread(b, 1, (size_t)sz, f) != (size_t)sz) { perror(p); exit(1); }
    fclose(f); *n = (size_t)sz / width; return b;
}
#define NONE 0xFFFFFFFFU

int main(int argc, char **argv) {
    if (argc < 4) { fprintf(stderr, "usage: dom INDEX ROOT OUT\n"); return 2; }
    size_t n, n2, n_names, n_refs;
    uint32_t *dname = slurp(argv[1], "d.name", 4, &n), *nt = slurp(argv[1], "d.nt", 4, &n2), *nv = slurp(argv[1], "d.nv", 4, &n2);
    uint32_t *refs = slurp(argv[1], "refs", 4, &n_refs); free(slurp(argv[1], "n.pre", 4, &n_names));
    uint32_t root = (uint32_t)strtoul(argv[2], NULL, 10);
    if (root >= n) { fprintf(stderr, "dom: no declaration %u\n", root); return 1; }
    uint32_t *decl_of = malloc((n_names + 1) * 4); for (size_t i = 0; i <= n_names; i++) decl_of[i] = NONE;
    for (size_t i = 0; i < n; i++) decl_of[dname[i]] = (uint32_t)i;
    uint64_t *off = malloc((n + 1) * 8); off[0] = 0;
    for (size_t i = 0; i < n; i++) off[i + 1] = off[i] + nt[i] + nv[i];
    if (off[n] != n_refs) { fprintf(stderr, "dom: the index is inconsistent\n"); return 1; }
    for (size_t i = 0; i < n_refs; i++) { refs[i] = decl_of[refs[i]]; if (refs[i] == NONE) { fprintf(stderr, "dom: a reference to no declaration\n"); return 1; } }

    /* depth-first search: postorder numbers */
    uint32_t *post = malloc(n * 4), *stack = malloc(n * 4); uint64_t *next = malloc(n * 8);
    uint8_t *seen = calloc(n, 1); uint32_t n_post = 0; size_t sp = 0;
    stack[sp++] = root; seen[root] = 1; next[root] = off[root];
    while (sp) {
        uint32_t u = stack[sp - 1];
        if (next[u] < off[u + 1]) {
            uint32_t v = refs[next[u]++];
            if (!seen[v]) { seen[v] = 1; next[v] = off[v]; stack[sp++] = v; }
        } else { post[u] = n_post++; sp--; }
    }
    uint32_t m = n_post;                                   /* reached; reverse postorder number = m - 1 - post */
    uint32_t *order = malloc((size_t)m * 4);
    for (size_t i = 0; i < n; i++) if (seen[i]) order[m - 1 - post[i]] = (uint32_t)i;
    /* predecessors, by reverse postorder number */
    uint64_t *poff = calloc((size_t)m + 1, 8);
    for (uint32_t k = 0; k < m; k++) { uint32_t u = order[k]; for (uint64_t e = off[u]; e < off[u + 1]; e++) poff[m - 1 - post[refs[e]] + 1]++; }
    for (uint32_t k = 0; k < m; k++) poff[k + 1] += poff[k];
    uint32_t *pred = malloc((poff[m] ? poff[m] : 1) * 4); uint64_t *fill = malloc((size_t)m * 8);
    for (uint32_t k = 0; k < m; k++) fill[k] = poff[k];
    for (uint32_t k = 0; k < m; k++) { uint32_t u = order[k]; for (uint64_t e = off[u]; e < off[u + 1]; e++) pred[fill[m - 1 - post[refs[e]]]++] = k; }
    uint32_t *idom = malloc((size_t)m * 4); for (uint32_t k = 0; k < m; k++) idom[k] = NONE;
    idom[0] = 0;
    int changed = 1, rounds = 0;
    while (changed) {
        changed = 0; rounds++;
        for (uint32_t b = 1; b < m; b++) {
            uint32_t d = NONE;
            for (uint64_t e = poff[b]; e < poff[b + 1]; e++) {
                uint32_t p = pred[e];
                if (idom[p] == NONE) continue;
                if (d == NONE) { d = p; continue; }
                uint32_t x = p, y = d;
                while (x != y) { while (x > y) x = idom[x]; while (y > x) y = idom[y]; }
                d = x;
            }
            if (d != idom[b]) { idom[b] = d; changed = 1; }
        }
    }
    uint32_t *out = malloc(n * 4); for (size_t i = 0; i < n; i++) out[i] = NONE;
    for (uint32_t k = 0; k < m; k++) out[order[k]] = order[idom[k]];
    FILE *f = fopen(argv[3], "wb"); if (!f || fwrite(out, 4, n, f) != n) { perror(argv[3]); return 1; } fclose(f);
    printf("{\"reached\": %u, \"edges\": %llu, \"rounds\": %d}\n", m, (unsigned long long)poff[m], rounds);
    return 0;
}
