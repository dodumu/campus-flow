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