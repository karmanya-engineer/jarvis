def synthesize_speech(self, text, voice_profile='default'):
    profile = self.voice_profiles.get(voice_profile, self.voice_profiles['default'])
    
    # Split text into sentences for more natural pacing
    sentences = self._split_into_sentences(text)
    audio_segments = []
    
    for sentence in sentences:
        # Generate speech with gTTS
        tts = gTTS(text=sentence, lang='en', slow=False)
        audio_io = io.BytesIO()
        tts.write_to_fp(audio_io)
        audio_io.seek(0)
        
        # Process each sentence individually
        segment = AudioSegment.from_mp3(audio_io)
        segment = self._apply_vocal_characteristics(segment, profile)
        
        # Add natural pause between sentences
        if len(audio_segments) > 0:
            segment = AudioSegment.silent(duration=150) + segment
            
        audio_segments.append(segment)
    
    # Combine all segments
    final_audio = sum(audio_segments)
    return final_audio

def _split_into_sentences(self, text):
    # Use spaCy for better sentence splitting
    nlp = spacy.load("en_core_web_sm")
    doc = nlp(text)
    return [sent.text for sent in doc.sents]