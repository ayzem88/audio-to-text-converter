# تحويل الصوت إلى نص / Audio to Text Converter

<div dir="rtl">

## نظرة عامة

أداة متقدمة لتحويل الملفات الصوتية إلى نصوص باستخدام OpenAI Whisper API. تدعم معالجة الملفات الصوتية الطويلة بتقسيمها إلى أجزاء صغيرة.

## المميزات

- 🎤 **تحويل الصوت إلى نص**: تحويل الملفات الصوتية (MP3, WAV, M4A, إلخ) إلى نصوص
- ⚡ **معالجة الملفات الطويلة**: تقسيم الملفات الكبيرة تلقائياً
- 🌍 **دعم اللغة العربية**: دعم ممتاز للغة العربية
- 📁 **معالجة المجلدات**: معالجة جميع الملفات في مجلد واحد
- 🔧 **متعدد الصيغ**: دعم MP3, WAV, M4A, MP4, MKV, AAC, FLAC, OGG

## التثبيت

### المتطلبات

- Python 3.7 أو أحدث
- OpenAI API key
- pydub (للمعالجة الصوتية)
- ffmpeg (للمعالجة المتقدمة)

### خطوات التثبيت

1. استنسخ المستودع:
```bash
git clone https://github.com/ayzem88/audio-to-text-converter.git
cd audio-to-text-converter
```

2. قم بتثبيت المتطلبات:
```bash
pip install openai pydub
```

3. قم بتعيين مفتاح API:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

أو أضفه في ملف `.env`:
```
OPENAI_API_KEY=your-api-key-here
```

## الاستخدام

### الطريقة الأساسية

```bash
python audio-to-txt.py
```

### الطريقة المتقدمة (مع ffmpeg)

```bash
python "audio-to-txt - 2.py"
```

ضع ملفاتك الصوتية في مجلد `المقطع الصوتي/` وسيتم تحويلها تلقائياً.

## هيكل المشروع

```
تحويل الصوت إلى نص/
├── audio-to-txt.py              # الطريقة الأساسية
├── audio-to-txt - 2.py          # الطريقة المتقدمة (مع ffmpeg)
├── المقطع الصوتي/               # مجلد الملفات الصوتية
│   └── [ملفات صوتية]
└── للتشغيل.txt                  # تعليمات التشغيل
```

## الملفات الرئيسية

- **audio-to-txt.py**: الطريقة الأساسية لتحويل الصوت إلى نص
- **audio-to-txt - 2.py**: الطريقة المتقدمة مع دعم أفضل للملفات الكبيرة

## ملاحظات مهمة

⚠️ **ملاحظة**: 
- يجب الحصول على مفتاح API من OpenAI
- الملفات الصوتية الكبيرة يتم تقسيمها تلقائياً
- النتائج تُحفظ في نفس مجلد الملف الصوتي بصيغة `.txt`

## التطوير المستقبلي

- [ ] واجهة رسومية (GUI)
- [ ] دعم المزيد من صيغ الصوت
- [ ] معالجة متعددة الملفات بشكل متوازي
- [ ] تحسين جودة التحويل

## المساهمة

نرحب بمساهماتكم! يرجى قراءة [CONTRIBUTING.md](CONTRIBUTING.md) للمزيد من التفاصيل.

## الترخيص

هذا المشروع مخصص للاستخدام الأكاديمي والبحثي.

## عن المطور

**أيمن الطيّب بن نجي** ([ayzem88](https://github.com/ayzem88))

خبير لغوي في معجم الدوحة التاريخي للغة العربية، مهتم بالأدوات والبرامج اللغوية، ومبرمج Vibe Coding.

🌐 **الموقع الشخصي**: [aymannji.com](https://www.aymannji.com/)

## منهج التطوير

أُعتمد في مشاريعي البرمجية على منهج Vibe Coding؛ أسلوب يتجاوز كتابة كلّ سطر يدوياً، إذ أوجّه نماذج الذكاء الاصطناعي بوصف منطقي وواضح للوظيفة المطلوبة، ثم أُقيّم النتائج وأُدخِل التحسينات.

هذا النهج يعزّز السرعة في إنشاء النماذج الأولية والوِحدات البرمجية، ويمنحني تركيزاً أكبر على التصوّر العام والتصميم بدلاً من التفاصيل الدقيقة.

في هذا المستودع، تجد أدوات ومشاريع بُنيت بهذه المقاربة — يُرحّب بتجربتها والمساهمة فيها.

## المطور

تم تطوير هذا المشروع بواسطة **أيمن الطيّب بن نجي** ([ayzem88](https://github.com/ayzem88))

---

# [English]

<div dir="ltr">

## Overview

An advanced tool for converting audio files to text using OpenAI Whisper API. Supports processing long audio files by splitting them into smaller chunks.

## Features

- 🎤 **Audio to Text Conversion**: Convert audio files (MP3, WAV, M4A, etc.) to text
- ⚡ **Long File Processing**: Automatically split large files
- 🌍 **Arabic Language Support**: Excellent support for Arabic language
- 📁 **Folder Processing**: Process all files in a folder
- 🔧 **Multiple Formats**: Support for MP3, WAV, M4A, MP4, MKV, AAC, FLAC, OGG

## Installation

### Requirements

- Python 3.7 or later
- OpenAI API key
- pydub (for audio processing)
- ffmpeg (for advanced processing)

### Installation Steps

1. Clone the repository:
```bash
git clone https://github.com/ayzem88/audio-to-text-converter.git
cd audio-to-text-converter
```

2. Install requirements:
```bash
pip install openai pydub
```

3. Set API key:
```bash
export OPENAI_API_KEY="your-api-key-here"
```

Or add it to a `.env` file:
```
OPENAI_API_KEY=your-api-key-here
```

## Usage

### Basic Method

```bash
python audio-to-txt.py
```

### Advanced Method (with ffmpeg)

```bash
python "audio-to-txt - 2.py"
```

Place your audio files in the `المقطع الصوتي/` folder and they will be converted automatically.

## Project Structure

```
audio-to-text-converter/
├── audio-to-txt.py              # Basic method
├── audio-to-txt - 2.py          # Advanced method (with ffmpeg)
├── المقطع الصوتي/               # Audio files folder
│   └── [Audio files]
└── للتشغيل.txt                  # Usage instructions
```

## Main Files

- **audio-to-txt.py**: Basic method for audio to text conversion
- **audio-to-txt - 2.py**: Advanced method with better support for large files

## Important Notes

⚠️ **Note**: 
- You must obtain an API key from OpenAI
- Large audio files are automatically split
- Results are saved in the same folder as the audio file in `.txt` format

## Future Development

- [ ] Graphical user interface (GUI)
- [ ] Support for more audio formats
- [ ] Parallel multi-file processing
- [ ] Improve conversion quality

## Contributing

Contributions are welcome! Please read [CONTRIBUTING.md](CONTRIBUTING.md) for more details.

## License

This project is intended for academic and research use.

## About the Developer

**Ayman Atieb ben NJi** ([ayzem88](https://github.com/ayzem88))

Linguistic expert at the Historical Dictionary of the Arabic Language of Qatar (Doha Dictionary), interested in linguistic tools and software, and a Vibe Coding programmer.

🌐 **Personal Website**: [aymannji.com](https://www.aymannji.com/)

## Development Approach

I adopt the Vibe Coding paradigm in my software projects: rather than writing every line manually, I direct AI models with clear natural-language descriptions of the desired functionality, then evaluate and refine the generated code.

This approach accelerates prototype and module creation, allowing me to focus more on concept and design than on low-level implementation details.

In this repository you'll find tools and projects developed with this mindset — feel free to explore and contribute.

## Developer

Developed by **Ayman Atieb ben NJi** ([ayzem88](https://github.com/ayzem88))

</div>

