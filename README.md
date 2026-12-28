# Find the Bug

Ten small pull requests. The code is tidy and the tests pass, but each one has a bug that would reach your users.

Reading code you didn't write is now a large part of the job, and interviews are starting to test it. Each of these takes about five minutes.

| | Pull request | Level |
| --- | --- | --- |
| 1 | [Tell the waitlist when seats open](01-waitlist/) | Easy |
| 2 | [Support shifts](02-night-shift/) | Easy |
| 3 | [Lighter order summary](03-order-summary/) | Easy |
| 4 | [Monthly renewals](04-month-end/) | Medium |
| 5 | [Nicer report names](05-report-names/) | Easy |
| 6 | [Group the digest by project](06-daily-digest/) | Medium |
| 7 | [Open files in shared folders](07-shared-folders/) | Medium |
| 8 | [Flag tickets that wait too long](08-old-tickets/) | Medium |
| 9 | [Show one rating per course](09-course-rating/) | Medium |
| 10 | [Ask people to update](10-update-prompt/) | Easy |

## How to do one

1. Open a pull request above. Read what it should do, then read the change.
2. Decide whether you'd approve it. Write your comment as if the author will read it.
3. Name an input that breaks it. "This looks risky" is a feeling; an input is a review.
4. Open **The bug** and compare.

You can do them all in your browser. To run the code you need Python 3.11 or newer, and nothing to install:

```sh
git clone https://github.com/codebaobab-hq/find-the-bug.git
cd find-the-bug/01-waitlist
python3 -m unittest test_change   # passes
python3 -m unittest test_bug      # fails
```

## What a good comment looks like

> If two people in a row both fit, the second one is skipped, because we remove from the list while looping over it. Could we loop over a copy, and add a test with two matches?

It says what goes wrong, when, why, and what to do next.

## Questions to ask every time

- What input did the tests leave out?
- What happens with none, one, two in a row, or a very large number?
- Does this function do what its name suggests?
- Is each step working from the original value, or from the last result?

## Contributing

Have a bug that fooled you? Open a pull request with the same five files, then run `python3 check.py`. Use code you wrote yourself, never code from your employer.

## About

Made by [CodeBaobab](https://codebaobab.com), interview practice for engineers who code with AI. For larger pull requests with comments and feedback, try the [code review lab](https://codebaobab.com/code-review).

The text is licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and the code under [MIT](LICENSE-CODE).
