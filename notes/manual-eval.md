# Manual eval — run 1
Date: 2026-12-16
Model: llama3.2 | Chunk size: 500 | Top K: 4

| id | Answer grade | Right source? | Notes |
|---|---|---|---|
| skip-03 | Partial | Yes | Xfail correct; skip explanation wrong (said "expect to pass if conditions met" instead of "not run at all"). Right page retrieved, so generation issue. Extra source: doctest.rst |
| skip-04 | Yes | Yes | Correct explanation . Right pages is retrieved . Extra source: dcotest.rst |
| skip-01 | Yes | Yes | Correct explanation . Right pages is retrieved . Extra source: dcotest.rst |
| skip-02 | Yes | Yes | Correct explanation . Right pages is retrieved . Extra source: output.rst and mark.rst |
| refuse_01 | Wrong | N/A | Explained the Junit instead of refusing|
| Fixture-01 | Yes | Yes | Correct explanation . Right pages is retrieved . Extra source: writing_plugins.rst and goodpractices.rst |
| Fixture-02 | Yes | Yes |Correct explanation . Right pages is retrieved . Extra source: anatomy.rst and goodpractices.rst |
| Fixture-02 | Yes | Yes |Correct explanation . Right pages is retrieved . Extra source: xunit_setup.rst |
refuse_02 | Yes | N/A | Refused to answer|

