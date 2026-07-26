import imageio
from PIL import Image

def convert_webp_to_mp4(webp_path, mp4_path):
    # Read the animated webp using Pillow
    img = Image.open(webp_path)
    
    frames = []
    try:
        while True:
            # Convert to RGB as webp might be RGBA
            rgb_frame = img.convert('RGB')
            frames.append(rgb_frame)
            img.seek(img.tell() + 1)
    except EOFError:
        pass # end of sequence

    if not frames:
        print("No frames found in the webp image.")
        return

    # Try to extract duration per frame (in milliseconds) from image info
    # Default to 100ms (10 fps) if not available
    duration_ms = img.info.get('duration', 100)
    if duration_ms == 0:
        duration_ms = 100

    fps = 1000.0 / duration_ms

    print(f"Converting {len(frames)} frames at {fps} fps to {mp4_path}...")
    
    writer = imageio.get_writer(mp4_path, fps=fps, macro_block_size=2)
    for frame in frames:
        import numpy as np
        writer.append_data(np.array(frame))
    writer.close()
    
    print("Done!")

if __name__ == '__main__':
    convert_webp_to_mp4('boilerplate_agent_demo.webp', 'boilerplate_agent_demo.mp4')

