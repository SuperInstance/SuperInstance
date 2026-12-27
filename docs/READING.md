# What Others Have Found

> *A boat that only reads its own log runs aground on charted rocks.*

Work by other people that bears on ours, checked on 24 December 2026 by opening each page. It starts with what cuts **against** us, because that is the useful
part. "Preprint" means nobody has formally reviewed it yet.

## Against us

**Close is not the same.** Matching a request to something already learned fails quietly when the opposite is worded almost alike.
[vCache](https://arxiv.org/abs/2502.03771) (Schroeder et al., ICLR 2026) argues that one fixed similarity threshold gives no guarantee about errors, and learns a threshold for each
entry. [Cao](https://arxiv.org/abs/2504.00584) (2025, preprint) finds that text embeddings often take a sentence and its negation for the same thing.
*For us:* [cudaclaw](https://github.com/SuperInstance/cudaclaw) took "do not hold the haze" for "hold the haze" until 1.2.0. [pincher](https://github.com/SuperInstance/pincher) still
works with fixed thresholds.

**A small model does not know when to ask.** Letting a local model decide by its own confidence when to call a big one helped on reading and on sorting by
topic. On knowledge and reasoning it was no better than chance, because small models are confident and wrong
([Hossen et al.](https://arxiv.org/abs/2610.23249), 2026, preprint). *For us:* System Two should not be the only one to decide when System Three is called.
Tests, limits and people are better alarms.

**A chain proves that nothing was changed, not that everything was written down.** [Zhao et al.](https://arxiv.org/abs/2610.07459) (2026, preprint) ask for three things
before a claim about an agent can be checked: a record kept by somebody else, a permission tied to the exact action, and completeness.
[RFC 9943](https://datatracker.ietf.org/doc/draft-ietf-scitt-architecture/) (2026), the new standard for such receipts, says the same of its own: a receipt shows that a statement was registered,
not that it is true. *For us:* our receipts are integrity. A [witness](https://c2sp.org/tlog-witness) worth the name is run by somebody else.

**A fixed trigger on a camera misses things.** [Reducto](https://www.cs.princeton.edu/~ravian/publications/reducto_sigcomm20.pdf) (Li et al., SIGCOMM 2020) found that a fixed pixel-difference threshold almost
never reached its accuracy target, since the right one moves with the picture. *For us:* [telltape](https://github.com/SuperInstance/telltape)'s gate is a fixed threshold. "At
most one false event per stream per day" is a target we have not yet shown.

**A good simulation can still pick the wrong winner.** See the [objections](https://github.com/SuperInstance/Reverse-Actualization-Harness/blob/main/notes/002-objections.md) to our own newest idea.

## With us, or ahead of us

**Decide outside the model.** [CaMeL](https://arxiv.org/abs/2503.18813) (Debenedetti et al., 2025, preprint) puts a plain, checkable layer around a language model, so that what the model reads
cannot change what the program does. It still solved 77% of its test tasks, against 84% with no defence. *For us:* that is [jacquard](https://github.com/SuperInstance/jacquard)'s shape. CaMeL also tracks
where each argument *came from*, which jacquard does not.

**Git as the agents' shared memory.** [Sarkar](https://arxiv.org/abs/2606.19616) (2026, preprint) keeps a signed, append-only log of who is doing what in git, and reports that agents stopped redoing each
other's work. *For us:* the nearest neighbour of [git.pp](https://github.com/SuperInstance/git.pp), and worth comparing notes with.

**Replicas that merge.** [Eg-walker](https://arxiv.org/abs/2409.14252) (Gentle and Kleppmann, 2024) is the one to know for merging text that was edited apart, and
[Kleppmann](https://martin.kleppmann.com/papers/bft-crdt-papoc22.pdf) (2022) for what changes when a replica lies. *For us:* [SmartCRDT](https://github.com/SuperInstance/SmartCRDT) assumes honest replicas.

**The spreadsheet, taken seriously.** [Build Systems à la Carte](https://www.microsoft.com/en-us/research/uploads/prod/2020/04/build-systems-jfp.pdf) (Mokhov et al.) explains what Excel and a build tool have in common, and which
tricks each one lacks. *For us:* the best map there is of the ground [quilt](https://github.com/SuperInstance/quilt) stands on.

**One behaviour in many languages, and how to say so.** [WFDB-x](https://arxiv.org/abs/2611.01358) (Sameni, 2026, preprint) states its claim with the number of cases, the platform and the reference
program. *For us:* the way to talk about cells on many substrates.

**Three values are enough for a lot.** [BitNet b1.58 2B4T](https://arxiv.org/abs/2504.12285) (Ma et al., 2025, preprint) reports a language model with weights of only −1, 0 and +1
that keeps up with ordinary models of its size. *For us:* why {−1, 0, +1} is worth caring about. [ternary-types](https://github.com/SuperInstance/ternary-types) is a careful little number type, not a model.

---

*Found a paper that proves us wrong? That is the best kind. Open an issue.*
