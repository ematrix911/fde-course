# Episode 1 quiz (answers at the bottom: try first!)

1. A client says "the AI answer is wrong". What is the FIRST thing a forward deployed engineer does?
   a) Rewrite the whole app  b) Reproduce the problem and look at the real input and output  c) Switch to a bigger model
2. Where should an API key live?
   a) In the code  b) In a git-tracked file  c) In a git-ignored `.env` file or a secret manager
3. Our first call failed with `404 NOT_FOUND ... model is no longer available`. What does that tell you?
   a) Your internet is down  b) The model name is retired: read the error and use the suggested one  c) Your key is wrong
4. Which HTTP method did we use to send a question to /ask, and why?
   a) GET, to read  b) POST, because we send data in the body
5. You leaked a real key by mistake. What is the correct order?
   a) Delete the commit and hope  b) Revoke/rotate the key first, then clean the repo  c) Ignore it if the repo is small

Interview question: "A customer says our AI assistant gave a wrong answer yesterday. Walk me through your first hour."
Good answers: ask for the exact input, time and user; reproduce; check logs; separate model vs data vs prompt vs code;
fix or workaround; tell the customer what happened; add a test so it cannot return.

Answers: 1 b, 2 c, 3 b, 4 b, 5 b
