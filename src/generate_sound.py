from stable_audio_3 import StableAudioModel
import soundfile as sf

print("Loading model...")

model = StableAudioModel.from_pretrained("small-sfx")

print("Generating audio...")

audio = model.generate(
    prompt="",
    duration=5,
)

print("Audio shape:", audio.shape)


audio = audio[0]


audio = audio.transpose(1, 0)

print("Saving audio...")

sf.write(
    ".wav",
    audio,
    48000
)

print("Saved .wav")