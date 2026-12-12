# Synchronization of finite automata

- Citation key: `volkov2022synchronization`.
- Author: M. V. Volkov.
- Russian Mathematical Surveys 77(5), 819–891, bibliographic year 2022.
- English-version DOI: 10.4213/rm10005e.
- [Primary publisher text](https://www.mathnet.ru/php/archive.phtml?jrnid=rm&option_lang=eng&paperid=10005&wshow=paper).
- Reviewed 13 December 2026: Sections 1.1–1.2, deterministic automaton and
  reset-word definitions, and Lemma 1.1. Later algorithms, complexity results
  and conjecture discussions not audited. An attempted direct PDF link
  redirected to the portal; reading used the primary HTML.

## Existing state-recovery abstraction

A reset word maps every admitted starting state to one state. Applying
identical inputs does not by itself guarantee synchronization; a suitable
word is required. This is established finite-state theory.

For a precision controller, equal present statistics can coexist with different
retained modes. Re-observing those statistics need not recover the mode;
a synchronizing input, retained state or paid replay may be needed. That
application requires its actual transition and observation semantics.
An injected reset changes the controller and must include its numerical
and resource effects. No new automata theory or controller implementation
is established by this reading.
