
#!/usr/bin/python3

import string
f=open('/usr/share/licenses/imhex/LICENSE')
text=f.read()
f.close()

text=text.lower()

for ch in string.punctuation:
    text = text.replace(ch, ' ')

words=text.split()

counts={}
for word in words:
    if word in counts:
        counts[word]=counts[word]+1
    else:
        counts[word]=1

for i in range(10):
    best=None
    for word in counts:
        if best is None or counts[word] > counts[best]:
            best=word
    print(best, counts[best])
    del counts[best]
