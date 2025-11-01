import sounddevice as sd
import numpy as np
from queue import Queue
from threading import Thread, Event
from loguru import logger
from typing import Optional, Callable
import wave
import tempfile
from pathlib import Path


class AudioCapture:
    """Captures audio from the microphone in real-time"""
    
    def __init__(
        self,
        sample_rate: int = 16000,
        channels: int = 1,
        chunk_duration: int = 30,  # seconds
        callback: Optional[Callable[[bytes], None]] = None
    ):
        self.sample_rate = sample_rate
        self.channels = channels
        self.chunk_duration = chunk_duration
        self.callback = callback
        
        self.audio_queue: Queue = Queue()
        self.recording = False
        self.stop_event = Event()
        self.thread: Optional[Thread] = None
        
        logger.info(f"AudioCapture initialized: {sample_rate}Hz, {channels} channel(s)")
    
    def start(self):
        """Start recording audio"""
        if self.recording:
            logger.warning("Already recording")
            return
        
        self.recording = True
        self.stop_event.clear()
        self.thread = Thread(target=self._record_loop, daemon=True)
        self.thread.start()
        logger.info("Audio recording started")
    
    def stop(self):
        """Stop recording audio"""
        if not self.recording:
            return
        
        self.recording = False
        self.stop_event.set()
        
        if self.thread:
            self.thread.join(timeout=5)
        
        logger.info("Audio recording stopped")
    
    def _record_loop(self):
        """Main recording loop"""
        try:
            # Calculate chunk size
            chunk_samples = self.sample_rate * self.chunk_duration
            
            def audio_callback(indata, frames, time_info, status):
                """Called for each audio block"""
                if status:
                    logger.warning(f"Audio callback status: {status}")
                self.audio_queue.put(indata.copy())
            
            # Start the audio stream
            with sd.InputStream(
                samplerate=self.sample_rate,
                channels=self.channels,
                callback=audio_callback,
                dtype=np.int16
            ):
                logger.info("Audio stream opened")
                
                buffer = []
                buffer_samples = 0
                
                while not self.stop_event.is_set():
                    # Get audio data from queue
                    try:
                        data = self.audio_queue.get(timeout=0.1)
                        buffer.append(data)
                        buffer_samples += len(data)
                        
                        # When we have enough samples, process the chunk
                        if buffer_samples >= chunk_samples:
                            audio_chunk = np.concatenate(buffer)
                            
                            # Trim to exact chunk size
                            audio_chunk = audio_chunk[:chunk_samples]
                            
                            # Save to temporary file and call callback
                            if self.callback:
                                audio_file = self._save_to_wav(audio_chunk)
                                self.callback(audio_file)
                            
                            # Reset buffer
                            buffer = []
                            buffer_samples = 0
                            
                    except:
                        continue
                
                # Process any remaining audio
                if buffer and self.callback:
                    audio_chunk = np.concatenate(buffer)
                    audio_file = self._save_to_wav(audio_chunk)
                    self.callback(audio_file)
                    
        except Exception as e:
            logger.error(f"Error in recording loop: {e}")
            raise
    
    def _save_to_wav(self, audio_data: np.ndarray) -> str:
        """Save audio data to a temporary WAV file"""
        try:
            # Create temp file
            temp_file = tempfile.NamedTemporaryFile(
                suffix='.wav',
                delete=False
            )
            temp_path = temp_file.name
            temp_file.close()
            
            # Write WAV file
            with wave.open(temp_path, 'wb') as wf:
                wf.setnchannels(self.channels)
                wf.setsampwidth(2)  # 16-bit audio
                wf.setframerate(self.sample_rate)
                wf.writeframes(audio_data.tobytes())
            
            logger.debug(f"Saved audio chunk to {temp_path}")
            return temp_path
            
        except Exception as e:
            logger.error(f"Error saving audio to WAV: {e}")
            raise
    
    def is_recording(self) -> bool:
        """Check if currently recording"""
        return self.recording
    
    @staticmethod
    def list_devices():
        """List available audio devices"""
        devices = sd.query_devices()
        logger.info("Available audio devices:")
        for idx, device in enumerate(devices):
            logger.info(f"  [{idx}] {device['name']}")
        return devices

