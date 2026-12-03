# Unit JSON (data/U01.json ... U10.json). "Unit N" = Lesson N (第N课) of Boya Chinese Elementary I.
{
 "unit": 1,
 "title_zh": "你好", "title_p": "Nǐ hǎo", "title_ru": "Здравствуйте",
 "words": [   // ALL New Words (生词) of the lesson from the Student's Book + extra words from the Workbook lesson pages
   {"h":"老师","p":"lǎoshī","pos":"n.","ru":"учитель","en":"teacher",
    "ex":{"zh":"他是老师。","p":"Tā shì lǎoshī.","ru":"Он учитель."},   // SHORT example YOU write, using only words up to this lesson
    "src":"SB"}            // "SB" = Student's Book new word; "WB" = extra word found only in Workbook exercises; "PN" = proper noun (names/places)
 ],
 "grammar": [   // every 语言点 / Language Point of the lesson (+ phonetics rules for Unit 1: tones, 不/一 tone change, 3rd tone sandhi, neutral tone)
   {"title":"Предложение с 是", "formula":"A + 是 + B / A + 不是 + B",
    "ru":"Простое объяснение по-русски, 2–5 предложений: когда и как используется, где отрицание, типичные ошибки.",
    "examples":[{"zh":"我是学生。","p":"Wǒ shì xuésheng.","ru":"Я студент.","note":"подлежащее → 是 → кто/что"}]}  // 2–3 examples, written by you
 ],
 "twins": [["人","入","人 rén «человек» — левая черта длиннее, расходится вниз; 入 rù «входить» — правая черта главная"]],  // 2–5 look-alike pairs relevant to this lesson's characters (pairs may include characters from earlier lessons)
 "questions": [   // EXACTLY 15, varied, workbook-style, only vocabulary up to this lesson
   {"type":"pinyin","h":"老师","options":["lǎoshī","láoshī","lǎoshí","lāoshī"],"answer":0,"explain":"RU: lǎo — 3-й тон, shī — 1-й тон …"},  // tone traps!
   {"type":"meaning","h":"谢谢","options":["спасибо","пожалуйста","до свидания","извините"],"answer":0,"explain":"…"},
   {"type":"order","ru":"Я не учитель.","tokens":["我","不","是","老师"],"p":"Wǒ bú shì lǎoshī.","explain":"Формула: подлежащее + 不 + 是 + …"},  // tokens IN CORRECT ORDER (app shuffles); 3–7 tokens; punctuation not included
   {"type":"fill","zh":"你是老师___？","p":"Nǐ shì lǎoshī ___?","ru":"Вы учитель?","options":["吗","呢","什么","哪"],"answer":0,"explain":"…"},  // ___ marks the gap; particles, measure words, question words, 不/没, 也, 在 etc.
   {"type":"twin","q":"Какой иероглиф означает «человек»?","options":["人","入","八","大"],"answer":0,"explain":"визуальная разница…"}
 ]
 // question mix: 4 pinyin, 3 meaning, 3 order, 3 fill, 2 twin
}
Rules:
- Pinyin with tone marks (ā á ǎ à), Hanyu Pinyin standard as in the book (e.g. xuésheng, bú shì with tone change written as the book does in lesson vocab: use dictionary tones in "p" of words, but actual pronounced tones in example/order "p" may follow book convention).
- Russian translations natural and short. "en" = the English gloss given in the book's word list (short).
- Do NOT copy the textbook dialogues/texts or workbook exercise sentences verbatim. Word lists (word, pinyin, part of speech, gloss) are fine to take. Example sentences and test items must be your own, in the same style and using the lesson's vocabulary.
- Valid JSON, UTF-8, no comments.
