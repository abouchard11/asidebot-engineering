# AsideBot · Who saw the answer?

[**Try the two views**](https://asidebot.com/?via=github-study#demo) · [Watch the 25-second simulation](https://asidebot.com/asidebot-two-phones.mp4) · [Open the Telegram demo](https://t.me/AsideBotDemo)

Mia asks a question in a Telegram group. A screenshot from her phone shows exactly the answer she needed. **How would you know if everyone else saw it too?**

[![Two fictional member screens. Mia and Sam both see the question and the next group message. Only Mia sees the reply about the replay.](member-views.svg)](https://asidebot.com/?via=github-study#demo)

[AsideBot](https://asidebot.com/?via=github-study) reads your Telegram group on its own, and when a member asks something about your group, only that member sees the answer, right in the chat, while everyone else keeps talking.

## A test you can run in a browser

1. Open the [interactive group example](https://asidebot.com/?via=github-study#demo). In **Mia’s view**, tap **How long can I watch the replay?** Her answer says seven days.
2. Switch to **Another member**. You’re now Sam. Both replay questions and Sam’s comment about the workout are still visible. Neither answer is there.
3. Switch back to **Mia’s view**. Both replies should be there again.

The web example uses sample answers. In the Telegram demo, ordinary questions you type are public. Use the samples in the pinned message to try it without posting. Group admins can review saved questions and answers. Another member can request a separate reply.

## What I check

I compare two member views at the same point in a conversation, before anyone requests another answer. Each view is an ordered list of messages. In the example above, removing Mia’s answer from her list should leave exactly what Sam sees.

That comparison alone has a blind spot. If neither member received a reply, the lists would still match. So the test also checks that Mia received the expected answer **once**, under the right question.

| Change to the example | Why the check should fail |
| --- | --- |
| Copy Mia’s answer to Sam’s screen | The answer is correct and the audience is wrong. |
| Remove the answer from both screens | The conversation matches, but Mia got no help. |
| Put the reply under an identical question from someone else | Counting answers misses a reply attached to the wrong message. |
| Drop the next public message | The private answer displaced part of the conversation. |
| Invent a venue change | The example has no confirmed answer. A group admin needs to check. |

## Run the comparison locally

[The nine tests](test_views.py) use fictional, hand-labeled messages and Python 3.8+ with no packages or network access.

```sh
python3 test_views.py -v
```

Try changing Sam’s list to `SAM = [QUESTION, REPLY, CHAT]`. The test named `test_only_the_asker_sees_the_answer` should fail even though Mia’s screen still looks perfect.

These checks evaluate the example snapshots. They cannot establish real Telegram delivery, model accuracy or production privacy. The product implementation stays private.

---

Built by [Alex Bouchard](https://github.com/abouchard11) at [MidnightDev](https://midnightdev.dev) · [Explore AsideBot](https://asidebot.com/?via=github-study) · [Try a sample group](https://asidebot.com/demo?via=github-study)
