import os
import openai

from pydub import AudioSegment

def split_audio(file_path, file_format, chunk_length_ms=10*60*1000):
    audio = AudioSegment.from_file(file_path, file_format)
    chunks = []
    for i in range(0, len(audio), chunk_length_ms):
        chunks.append(audio[i:i + chunk_length_ms])
    return chunks

def transcribe_audio_chunks(chunks, file_format, model="whisper-1"):
    transcripts = []
    for chunk in chunks:
        with open("temp_chunk." + file_format, "wb") as f:
            chunk.export(f, format=file_format)
        
        with open("temp_chunk." + file_format, "rb") as f:
            transcript = openai.Audio.transcribe(model=model, file=f)

            transcripts.append(transcript["text"])
    return transcripts

def main():
    # Set your OpenAI API key here
    # openai.api_key = "YOUR_API_KEY_HERE"
    openai.api_key = os.getenv("OPENAI_API_KEY")  # أو استخدم متغير البيئة

    # Input directory path and format
    input_dir_path = r"المقطع الصوتي"
    input_file_format = "mp3"

    # Iterate through all audio files in the directory
    for file_name in os.listdir(input_dir_path):
        if file_name.endswith(input_file_format):
            input_file_path = os.path.join(input_dir_path, file_name)
            
            # Split the audio file into chunks
            audio_chunks = split_audio(input_file_path, input_file_format)

            # Transcribe each chunk
            transcripts = transcribe_audio_chunks(audio_chunks, input_file_format)

            # Combine the transcripts and save them to a text file
            full_transcript = " ".join(transcripts)
            output_file_path = os.path.join(input_dir_path, file_name[:-4] + ".txt")
            with open(output_file_path, "w", encoding="utf-8") as f:
                f.write(full_transcript)

if __name__ == "__main__":
    main()
