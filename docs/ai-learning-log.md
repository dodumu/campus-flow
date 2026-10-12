# CampusFlow — AI Learning Log

This is a structured draft, not evidence of completed independent experiments. Each fellow must record at least three genuine interactions. Replace prompts and observations with what you actually did.

## Engineer B

### Interaction 1 — Python exceptions and input validation
Problem: Prevent blank staff names and unknown ticket IDs from changing data.
My initial understanding: [Write your own initial understanding.]
Actual prompt to AI: [Paste the prompt you used.]
Useful AI guidance: `ValueError` can communicate invalid business operations to the CLI.
My independent experiment/test: [Describe the exact experiment you personally ran.]
Actual observed output: [Paste actual output, not expected output.]
Verification source or result: [Test command and observed result.]
Decision: [Accepted/improved/rejected, with reason.]
Related file/commit: `campusflow/workflow.py`, `tests/test_workflow.py`; [add SHA].
What I can explain without AI: [Your own explanation.]

### Interaction 2 — Sorting with a key function
Problem: Sort by priority first and numeric ticket ID second.
My initial understanding: [Write your own initial understanding.]
Actual prompt to AI: [Paste your actual prompt.]
Useful AI guidance: Python's `sorted()` accepts a tuple-valued key.
My independent experiment/test: [Run a small example and record what happened.]
Actual observed output: [Paste output.]
Verification source or result: [Test or documentation reference.]
Decision: [Accepted/improved/rejected, with reason.]
Related file/commit: `campusflow/reports.py`, `tests/test_reports.py`; [add SHA].
What I can explain without AI: [Your own explanation.]

### Interaction 3 — Critical evaluation of an AI suggestion
Problem: [Describe an actual suggestion you questioned.]
My initial understanding: [Your initial view.]
Actual prompt to AI: [Paste your actual prompt.]
Useful AI guidance: [Summarize what AI suggested.]
My independent experiment/test: [Run a counterexample or edge-case test.]
Actual observed output: [Paste actual output.]
Verification source or result: [Provide test or reference.]
Decision: [Describe precisely what you changed, improved, or rejected and why.]
Related file/commit: [Path and SHA.]
What I can explain without AI: [Your own explanation.]

## Engineer A
Engineer A must add three separate, verified learning interactions using the assessment's required format.
# AI Learning Log — Engineer A

## Project: CampusFlow
**Role:** Engineer A — Ticket Creation and Validation

---

## Interaction 1: Debugging Ticket Creation

### Problem
My unit tests could not import the `create_ticket` function.

### AI Assistance
I received guidance on inspecting the saved `tickets.py` file
to determine whether the function was actually defined in the module.

### Learning Outcome
I learned that writing code in a conversation does not automatically
save it to my project. I also learned to distinguish between code
that has been discussed and code that exists in the actual file.

### Verification and Evaluation
I inspected the project file and used the findings to guide the
debugging process. This reinforced the importance of checking the
actual source code before assuming that an import error is caused
by the test itself.

---

## Interaction 2: Testing Ticket Functionality

### Problem
I needed to verify the behavior of ticket priority calculation,
input validation, and ticket creation.

### AI Assistance
I received guidance on running Python's built-in `unittest`
framework to discover and execute the project's tests.

### Learning Outcome
I learned how automated tests help verify expected behavior,
identify regressions, and provide evidence that individual
functions work as intended.

### Verification and Evaluation
I ran the following command:

`python3 -m unittest discover -s tests -v`

All 15 tests passed. This confirmed that the implemented
functions passed the test cases currently written. However,
passing tests alone does not prove that every possible input
or edge case has been handled correctly.

---

## Interaction 3: Git Workflow and Pull Requests

### Problem
I needed to submit my implementation for review without
merging unreviewed changes directly into the main branch.

### AI Assistance
I received guidance on checking Git status, pushing my feature
branch, and creating a GitHub pull request.

### Learning Outcome
I learned how feature branches isolate development work and how
pull requests support code review, collaboration, and controlled
integration into the main branch.

### Verification and Evaluation
I checked that my working tree was clean and created pull request
#2 from `feat/1-ticket-creation` into `main`.

The pull request is open for review. It has not yet been merged.

---
## Overall Critical Evaluation of AI Assistance

AI assistance helped me debug my code, understand automated
testing, and learn the Git and pull request workflow. However,
I learned that AI-generated explanations and code must be
verified against the actual project.

### Critical Evaluation: Debugging `create_ticket`

During development, my unit tests could not import the
`create_ticket` function. Rather than assuming the problem
was with the tests, I inspected the saved `campusflow/tickets.py`
file to check whether the function was actually defined there.

This investigation helped me identify the difference between
code discussed during a conversation and code saved in my
project. It reinforced the importance of checking the actual
source file before accepting an explanation about the cause
of an error.

### Evidence of Verification

I ran the test suite using:

`python3 -m unittest discover -s tests -v`

All 15 tests passed. This provides evidence that the implemented
functions pass the current test cases. However, passing tests
does not guarantee that every edge case has been handled or
that the entire application is complete.

### Lessons Learned

- AI is useful for explaining errors and suggesting debugging steps.
- I must inspect my actual files instead of assuming suggested code
  has been saved correctly.
- Automated tests provide evidence, but their coverage has limits.
- Code review and further testing are still necessary before integration.

Overall, I learned to use AI as a development aid rather than
a substitute for understanding, verification, and independent
technical judgment.
