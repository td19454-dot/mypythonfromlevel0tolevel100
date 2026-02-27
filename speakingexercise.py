import win32com.client as wincl
speaker_number = 1
spk = wincl.Dispatch("SAPI.SpVoice")
vcs = spk.GetVoices()
SVSFlag = 11
print(vcs.Item (speaker_number) .GetAttribute ("Name")) # speaker name
spk.Voice
spk.SetVoice(vcs.Item(speaker_number)) # set voice (see Windows Text-to-Speech settings)
l = ["trisha ","shubham","sudipta"]
for i in range(len(l)):
 spk.Speak(f" shoutout to{l[i]}")




# example 2
import win32com.client as wincl
speaker_number = 1
spk = wincl.Dispatch("SAPI.SpVoice")
vcs = spk.GetVoices()
SVSFlag = 11
print(vcs.Item (speaker_number) .GetAttribute ("Name")) # speaker name
spk.Voice
spk.SetVoice(vcs.Item(speaker_number)) # set voice (see Windows Text-to-Speech settings)
spk.Speak("I'll be here patiently waiting to see what you find   You're my life, my dream come true   When I see your face,   there's not a thing that I would change,   cause you're amazing, just the way you are")