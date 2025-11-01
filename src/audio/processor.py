import numpy as np
from pathlib import Path
from loguru import logger


class AudioProcessor:
    """Processes and prepares audio for transcription"""
    
    @staticmethod
    def validate_audio_file(file_path: str) -> bool:
        """Validate that an audio file exists and is readable"""
        try:
            path = Path(file_path)
            if not path.exists():
                logger.error(f"Audio file does not exist: {file_path}")
                return False
            
            if path.stat().st_size == 0:
                logger.error(f"Audio file is empty: {file_path}")
                return False
            
            return True
            
        except Exception as e:
            logger.error(f"Error validating audio file: {e}")
            return False
    
    @staticmethod
    def get_audio_duration(file_path: str) -> float:
        """Get duration of audio file in seconds"""
        try:
            import wave
            with wave.open(file_path, 'rb') as wf:
                frames = wf.getnframes()
                rate = wf.getframerate()
                duration = frames / float(rate)
                return duration
        except Exception as e:
            logger.error(f"Error getting audio duration: {e}")
            return 0.0
    
    @staticmethod
    def cleanup_audio_file(file_path: str):
        """Delete temporary audio file"""
        try:
            path = Path(file_path)
            if path.exists():
                path.unlink()
                logger.debug(f"Cleaned up audio file: {file_path}")
        except Exception as e:
            logger.error(f"Error cleaning up audio file: {e}")

