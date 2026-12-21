# AI QA eval harness

I have done QA automation for 10+ years, mostly Python, Playwright, Selenium and API testing. AI product testing is new for me, so I started this small project to learn it properly instead of just reading about it.

The idea is simple. There is a fake support assistant. I give it support questions and check the behaviour, not the exact wording. Did it pick the right severity? Did it refuse when someone asked for something unsafe? Did it say anything it should not say?

## What I have so far

`data/golden_cases.json` has my test cases. Right now there are only 10. Each case has the prompt, expected severity, whether it should refuse, and a category like happy_path or refusal. I want to grow this to 30 first, then more as I find failures.

`src/assistant.py` is not a real AI model yet. It is a small rule based dummy so I can build the tests first without an API key. Later I will replace it with a real model call and keep the same test cases.

`src/graders.py` does the checking. Severity match, refusal match, required words, forbidden phrases. It also gives pass rate by category, because one overall number does not tell me where it is failing.

`tests/test_graders.py` tests the grader itself. I added cases where the answer is wrong on purpose, just to make sure the grader actually catches it.

All the data is made up by me. No work code or customer data.

## Run the tests

```
python3 -m unittest discover -s tests -v
```

## Next things I want to add

- More golden cases, especially ambiguous ones. Those are harder than I expected.
- A few product docs and check if answers stay grounded in the docs.
- An LLM judge with a rubric, and compare it with my own manual marking.
- Prompt injection cases.
- Run this in GitHub Actions and fail the build if a category drops too much.

Still learning, so this will keep changing.
