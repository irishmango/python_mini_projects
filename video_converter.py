import ffmpeg
import sys
import os

SUPPORTED_FORMATS = (".mov", ".mp4", ".avi", ".mkv", ".wmv", ".flv", ".webm", ".m4v")

def convert_video(input_path, output_dir="converted"):
    os.makedirs(output_dir, exist_ok=True)
    name, _ = os.path.splitext(os.path.basename(input_path))
    mp4_output = os.path.join(output_dir, f"{name}.mp4")
    webm_output = os.path.join(output_dir, f"{name}.webm")

    try:
        # Convert to MP4 (H.264 + AAC)
        print("🎬 Converting to MP4...")
        (
            ffmpeg
            .input(input_path)
            .output(
                mp4_output,
                vcodec='libx264',
                acodec='aac',
                audio_bitrate='192k',
                video_bitrate='2500k',
                preset='medium',
                strict='experimental'
            )
            .run(overwrite_output=True, capture_stdout=True, capture_stderr=True)
        )
        print(f"✅ MP4 created with audio: {mp4_output}")

        # Convert to WebM (VP9 + Vorbis)
        print("🎥 Converting to WebM...")
        (
            ffmpeg
            .input(input_path)
            .output(
                webm_output,
                vcodec='libvpx-vp9',
                acodec='libvorbis',
                audio_bitrate='128k',
                video_bitrate='2000k'
            )
            .run(overwrite_output=True, capture_stdout=True, capture_stderr=True)
        )
        print(f"✅ WebM created with audio: {webm_output}")

    except ffmpeg.Error as e:
        print("❌ FFmpeg error:")
        print(e.stderr.decode())
        raise e

def convert_videos_batch(input_dir, output_dir="converted"):
    os.makedirs(output_dir, exist_ok=True)
    converted_count = 0
    failed_count = 0

    for filename in os.listdir(input_dir):
        if filename.lower().endswith(SUPPORTED_FORMATS):
            input_path = os.path.join(input_dir, filename)
            print(f"\n🎬 Processing: {filename}")
            try:
                convert_video(input_path, output_dir)
                converted_count += 1
            except Exception as e:
                print(f"❌ Failed to convert {filename}: {e}")
                failed_count += 1

    print(f"\n🎉 Done! {converted_count} videos converted.")
    if failed_count > 0:
        print(f"⚠️  {failed_count} videos failed.")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python video_converter.py <input_video_or_directory> [output_dir]")
        print("  Single file: python video_converter.py video.mov")
        print("  Batch mode:  python video_converter.py ./videos/")
    else:
        input_path = sys.argv[1]
        output_dir = sys.argv[2] if len(sys.argv) > 2 else "converted"

        if os.path.isdir(input_path):
            convert_videos_batch(input_path, output_dir)
        elif os.path.isfile(input_path):
            convert_video(input_path, output_dir)
        else:
            print(f"❌ Error: '{input_path}' is not a valid file or directory.")