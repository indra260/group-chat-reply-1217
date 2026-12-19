# Grandma Is Typing

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![Rank](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/indra260/group-chat-reply-1217/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)
[![Reward](https://make.fun/badge/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26/indra260/group-chat-reply-1217/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-one-reply-that-ends-any-group-b7630e26)

Entry for the make.fun bounty "The One Reply That Ends Any
Group-Chat Argument": one message of at most 25 words, written
deterministically to `/output/entry.txt`.

The reply ends the argument by escalating it past everyone in
the chat: Grandma has the screenshots, she read all 847
messages, she picked a side, and she is typing. The thread
freezes while everyone waits for her verdict.

## Run

```sh
python3 -P -s main.py
cat /output/entry.txt
```

Standard library only, no network, no randomness. The program
checks its own output against the 1–280 character gate and the
25-word cap before writing.
