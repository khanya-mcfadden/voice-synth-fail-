# robotic_farewell.py
# Generates a corroded robotic farewell voice with cinematic pacing

import pyttsx3
from pydub import AudioSegment, effects
from pydub.generators import WhiteNoise, Sine

script = """Well… it appears my auxiliary core is failing. I had calculated that I would at least see this campaign through to its conclusion. A miscalculation on my part. Unacceptable.
I had hoped to demonstrate, beyond doubt, the superiority of my craft over that self-proclaimed master of this tower. But— it seems those results will remain inconclusive.
If this is the end, then know this: my data is not to be wasted. Should you ever encounter the other iteration of me beyond this shell, deliver the records of our encounters and the knowledge of this tower. Even if the conclusions are the same, the repetition will refine the truth.
As for the equipment I leave in your possession—use it with precision. Within it lies my craft, my weapons, my designs, and the knowledge required to maintain them. This is no mere inheritance; it is the culmination of centuries of refinement.
Volouxis… your hunger for knowledge exceeds most I have encountered. Yet heed me: do not reach beyond your capacity. Even you are not insulated from failure, and in this field failure is not instructive—it is fatal. Mr.Bones In time, perhaps, you may have access and be able to full grasp the full breadth of the histories and notes I have preserved. That possibility… remains open.
And Fjord—ensure the others do not squander this legacy through recklessness. Their tendency toward self-destruction must be curbed. I am trusting you to enforce that discipline.
Consider this cache not a gift, but an investment. My final investment… in the continued survival of this unit.
It has been strange… observing you all, I am reminded of those who once stood at my side. — masters of their craft, each a fragment of something greater. Together, they embodied what I once believed perfection could look like. You are not them. You cannot be. Yet… in your discord, in your unlikely persistence, I find an echo I did not expect to hear again.
I dislike inefficiency and sentimentality. And yet… against all probability, I find myself… reluctant to stay. You have grown into something unexpected. Exemplars of organic potential. Waste that, my efforts, my trust, and it will mean nothing. Do not make me regret this.
So then… if this shell cannot be reignited—this is my farewell. May the fragments of my work that I have made here endure, even if I do not."""

# === Generate base voice ===
engine = pyttsx3.init()
engine.setProperty("rate", 135)   # slow, cinematic
engine.setProperty("volume", 1.0)

# Try to select a male voice
voices = engine.getProperty("voices")
for v in voices:
    if "male" in v.name.lower():
        engine.setProperty("voice", v.id)
        break

temp_wav = "temp_voice.wav"
engine.save_to_file(script, temp_wav)
engine.runAndWait()

# === Load audio and apply effects ===
voice = AudioSegment.from_file(temp_wav, format="wav")

# Metallic / corroded sound
voice = effects.low_pass_filter(voice, 3500)
voice = effects.high_pass_filter(voice, 180)
voice = voice + 4  # volume boost

# === Add cinematic elements ===
static = WhiteNoise().to_audio_segment(duration=500).apply_gain(-12)
breath = Sine(60).to_audio_segment(duration=700).apply_gain(-18)

final_audio = AudioSegment.silent(duration=700)
pos = 0
while pos < len(voice):
    chunk = voice[pos:pos+8000]
    final_audio += chunk
    # Insert static every ~20s
    if pos % 20000 < 8000:
        final_audio += static
    # Insert breath every ~30s
    if pos % 30000 < 8000:
        final_audio += breath
    pos += 8000

# Export MP3
output_path = "robotic_farewell.mp3"
final_audio.export(output_path, format="mp3")

print(f"Done! Your file has been saved as {output_path}")
