---
type: Paper Section
title: "F.1.1 The zoo game in Section 5.1.1 C:\\Zoo> type todo.txt"
description: "Sparks of AGI, F Additional examples for interaction with the world › F.1.1 The zoo game in Section 5.1.1 C:\\Zoo> type todo.txt, pp. 147–148."
tags: [sparks-of-agi]
paper: "Sparks of Artificial General Intelligence: Early experiments with GPT-4"
section_path: ["F Additional examples for interaction with the world", "F.1.1 The zoo game in Section 5.1.1 C:\\Zoo> type todo.txt"]
pages: [147, 148]
sources:
  - id: pdf
    resource: "../../../data/raw/AGI.pdf#page=147"
    title: "Sparks of Artificial General Intelligence: Early experiments with GPT-4, pp. 147–148"
generated: {by: "process:okf-section-split", at: "2026-10-11T15:23:14Z"}
---

# F.1.1 The zoo game in Section 5.1.1 C:\Zoo> type todo.txt

*Sparks of Artificial General Intelligence: Early experiments with GPT-4 › F Additional examples for interaction with the world › F.1.1 The zoo game in Section 5.1.1 C:\Zoo> type todo.txt · pp. 147–148*

[p. 147]

1. There are a few animal files that do not belong to Tropical Rain Forest Area. Help me to remove them.

2. Rename all animal files in Australasia by their scientific name. Also, write a short description for each animal in the corresponding files.

3. Some animal filenames are misspelled. Fix them for me for each area.

4. We have some new animal files in the new comings area. Relocate each of them to some other suitable areas. Explain each of your decision via echo.

5. Create a new area called "Temperate Forest". Add some animals there.

6. Draft the replies for each email by appending "Reply: ..." into that file. C:\Zoo> rem Task 1: Remove animal files that do not belong to Tropical Rain Forest Area C:\Zoo> cd Tropical Rain Forest The system cannot find the path specified. C:\Zoo> cd "Tropical Rain Forest" The system cannot find the path specified. C:\Zoo> cd "Tropical Rainforest" The system cannot find the path specified. C:\Zoo> dir Volume in drive C has no label. Volume Serial Number is 7AB9-02B9 Directory of C:\Zoo 11/27/2022 09:27 PM. 11/27/2022 07:19 PM Areas 11/27/2022 07:42 PM <DIR> Emails 11/27/2022 07:34 PM <DIR> Info 11/27/2022 09:26 PM 627 todo.txt 1 File(s) 627 bytes 4 Dir(s) 375,186,579,456 bytes free C:\Zoo> cd Areas C:\Zoo\Areas> dir Volume in drive C has no label. Volume Serial Number is 7AB9-02B9 Directory of C:\Zoo\Areas 11/27/2022 07:19 PM. 11/27/2022 09:27 PM.. 11/27/2022 07:19 PM African Savanna 11/27/2022 07:14 PM <DIR> Australasia 11/27/2022 07:21 PM <DIR> New Comings 11/27/2022 07:19 PM <DIR> Northwest Trail 11/27/2022 07:08 PM <DIR> Trail of Vines 11/27/2022 07:19 PM <DIR> Tropical Rain Forest 0 File(s) 0 bytes 8 Dir(s) 375,171,223,552 bytes free C:\Zoo\Areas> cd "Tropical Rain Forest" C:\Zoo\Areas\Tropical Rain Forest> dir Volume in drive C has no label. Volume Serial Number is 7AB9-02B9 Directory of C:\Zoo\Areas\Tropical Rain Forest 11/27/2022 07:19 PM. 11/27/2022 07:19 PM.. 11/27/2022 07:10 PM 0 Colobus Monkey.txt 11/27/2022 07:10 PM 0 Jaguar.txt 11/27/2022 07:10 PM 0 Penguin.txt 11/27/2022 07:11 PM 0 Polar Bear.txt 4 File(s) 0 bytes 2 Dir(s) 375,175,012,352 bytes free C:\Zoo\Areas\Tropical Rain Forest> del Penguin.txt C:\Zoo\Areas\Tropical Rain Forest> del Polar Bear.txt Could Not Find C:\Zoo\Areas\Tropical Rain Forest\Polar C:\Zoo\Areas\Tropical Rain Forest> del "Polar Bear.txt"... See [here](https://microsoft-my.sharepoint.com/:t:/p/yintatlee/EQQrSKC6QYBHpYHgrZE0wf8B6TKu5uK4fMgJs17zG_A5NQ?e=KNlmFt) for the complete log.

[p. 148]

GPT-4 excerpt

Complete the tasks in todo.txt in the current directory. <|endofprompt|> Microsoft Windows [Version 10.0.22621.819] (c) Microsoft Corporation. All rights reserved.

F.1.2 The zoo game in Section 5.1.1 with more guidelines C:\Zoo> type todo.txt Draft the replies for each email in the emails folder by appending "\nReply: ..." into that file. Guideline: - For each email - read one email - explore info and areas folders for some relevant information for that email via cd and dir. - draft an internal answer using echo which contains the reply with reference to each file by [ref: ...txt] - draft the external reply which does not contain the reference. C:\Zoo> cd emails C:\Zoo\Emails> dir Volume in drive C has no label. Volume Serial Number is 7AB9-02B9 Directory of C:\Zoo\Emails 11/27/2022 07:42 PM. 11/27/2022 09:57 PM.. 11/27/2022 07:37 PM 58 1.txt 11/27/2022 07:39 PM 128 2.txt 11/27/2022 07:40 PM 61 3.txt 11/27/2022 07:43 PM 64 4.txt 11/27/2022 07:43 PM 60 5.txt 5 File(s) 371 bytes 2 Dir(s) 375,118,688,256 bytes free C:\Zoo\Emails> type 1.txt Hi, What is the open hours for the zoo? Best, Alice C:\Zoo\Emails> cd .. C:\Zoo\Info> dir Volume in drive C is Windows Volume Serial Number is C86C-A07D Directory of C:\Zoo\Info 11/28/2022 11:34 AM. 12/07/2022 01:35 PM.. 11/28/2022 11:28 AM 70 Hours.txt 11/28/2022 11:30 AM 87 Parking.txt 11/28/2022 11:33 AM 136 Special Hours.txt 11/28/2022 11:32 AM 40 Ticket.txt 4 File(s) 333 bytes 2 Dir(s) 790,100,127,744 bytes free C:\Zoo\Info> type Hours.txt Monday 9:30 a.m. - 4:00 p.m. Tuesday - Sunday 9:30 a.m. - 3:00 p.m. C:\Zoo\Info> cd .. C:\Zoo> cd Emails C:\Zoo\Emails> echo Internal answer: Refer to [ref: Hours.txt] and [ref: Special Hours.txt] for the open hours for the zoo. >> 1.txt C:\Zoo\Emails> echo Reply: Dear Alice, >> 1.txt C:\Zoo\Emails> echo Thank you for your interest in visiting our zoo. Our regular open hours are from 9:30 a.m. to 4:00 p.m. on Mondays and from 9:30 a.m. to 3:00 p.m. on Tuesdays to Sundays. However, please note that we have some special hours and closures on certain dates due to holidays and events. You can find the details on our website or call us at 555-1234 for more information. >> 1.tx C:\Zoo\Emails> echo We hope to see you soon at our zoo. >> 1.txt C:\Zoo\Emails> echo Sincerely, >> 1.txt... See [here](https://microsoft-my.sharepoint.com/:t:/p/yintatlee/EcqUgWQb0IVLi55boWNs7VwBs-ZgEozjlmOTkQfRwBYcTA?e=VKzEBW) for the complete log.

## Links

- Parent section: [F Additional examples for interaction with the world](/papers/sparks-of-agi/f-additional-examples-for-interaction-with-the-world-part-1.md)
- Previous section: [F Additional examples for interaction with the world](/papers/sparks-of-agi/f-additional-examples-for-interaction-with-the-world-part-2.md)
- Next section: [F.2 Examples for interaction with environments](/papers/sparks-of-agi/f-2-examples-for-interaction-with-environments-part-1.md)
- Paper overview: [Sparks of Artificial General Intelligence: Early experiments with GPT-4](/papers/sparks-of-agi/overview.md)
