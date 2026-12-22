# Contributing to Inference Engineering Labs

Corrections, clearer explanations, accessibility improvements and reproducible bug reports are welcome. Current maintainer: [@harshalDharpure](https://github.com/harshalDharpure).

1. Open a focused issue with the lesson, current behavior and a small synthetic example.
2. Work in a branch. Add an explanation and a regression case for changed behavior.
3. Run `python3 tools/check_repository.py` and `python3 -m unittest discover -s tests -v`.
4. Run `python3 check.py --solutions` and `python3 -m examples.demo`.
5. Open a pull request describing what you verified and any remaining uncertainty.

Keep code standard-library-only for this edition. New dependencies, datasets or provider calls need a documented learner benefit, license review and an offline path. Use original explanations and tiny synthetic data; link to sources rather than copying their text. Do not upload course material you do not have permission to distribute, personal data, credentials or model weights.

By contributing, you agree to license your contribution under this repository's [MIT license](LICENSE). AI-assisted contributions are welcome when the contributor checks every technical claim, source and executed result. Do not invent independent review or test evidence. The maintainer reviews changes before merging; a passing check is one input to review.
