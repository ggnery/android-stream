from pdb import run
import threading
from audio import stream_audio
from video import run_video

def main():
    t1 = threading.Thread(target=stream_audio)
    t2 = threading.Thread(target=run_video)
    
    t1.start()
    t2.start()
    
    t1.join()
    t2.join()

if __name__ == "__main__":
    main()