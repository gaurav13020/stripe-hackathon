from openai import OpenAI
from loguru import logger
from pathlib import Path
from typing import Optional
from datetime import datetime
from ..models import TranscriptSegment, Transcript
from ..config import get_settings


class WhisperTranscriptionService:
    """Service for transcribing audio using OpenAI Whisper API"""
    
    def __init__(self):
        settings = get_settings()
        self.client = OpenAI(api_key=settings.openai_api_key)
        self.model = "whisper-1"
        logger.info("WhisperTranscriptionService initialized")
    
    def transcribe_audio_file(
        self,
        audio_file_path: str,
        language: Optional[str] = None
    ) -> Optional[TranscriptSegment]:
        """
        Transcribe an audio file using OpenAI Whisper API
        
        Args:
            audio_file_path: Path to the audio file
            language: Optional language code (e.g., 'en', 'es')
        
        Returns:
            TranscriptSegment or None if transcription fails
        """
        try:
            path = Path(audio_file_path)
            if not path.exists():
                logger.error(f"Audio file not found: {audio_file_path}")
                return None
            
            logger.info(f"Transcribing audio file: {audio_file_path}")
            
            # Open audio file and send to Whisper API
            with open(audio_file_path, "rb") as audio_file:
                params = {
                    "model": self.model,
                    "file": audio_file,
                    "response_format": "verbose_json"
                }
                
                if language:
                    params["language"] = language
                
                response = self.client.audio.transcriptions.create(**params)
            
            # Extract text and duration
            text = response.text
            duration = getattr(response, 'duration', 0.0)
            
            if not text or text.strip() == "":
                logger.warning("Transcription returned empty text")
                return None
            
            segment = TranscriptSegment(
                text=text,
                timestamp=datetime.now(),
                duration=duration
            )
            
            logger.info(f"Transcription successful: {len(text)} characters")
            logger.debug(f"Transcribed text: {text[:100]}...")
            
            return segment
            
        except Exception as e:
            logger.error(f"Error transcribing audio: {e}")
            return None
    
    def build_transcript(
        self,
        segments: list[TranscriptSegment],
        meeting_id: str
    ) -> Transcript:
        """
        Build a complete transcript from segments
        
        Args:
            segments: List of transcript segments
            meeting_id: Unique identifier for the meeting
        
        Returns:
            Complete Transcript object
        """
        if not segments:
            logger.warning("No segments provided to build transcript")
            return Transcript(
                segments=[],
                full_text="",
                meeting_id=meeting_id,
                start_time=datetime.now()
            )
        
        # Combine all segment texts
        full_text = " ".join(segment.text for segment in segments)
        
        # Get start and end times
        start_time = segments[0].timestamp
        end_time = segments[-1].timestamp
        
        transcript = Transcript(
            segments=segments,
            full_text=full_text,
            meeting_id=meeting_id,
            start_time=start_time,
            end_time=end_time
        )
        
        logger.info(
            f"Built transcript: {len(segments)} segments, "
            f"{len(full_text)} characters"
        )
        
        return transcript

