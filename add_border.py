
import os
import argparse
from PIL import Image, ImageOps

def add_border(image_path, output_path, border_percentage, color):
    """
    Adds a border to an image, making it square.

    Args:
        image_path (str): Path to the input image.
        output_path (str): Path to save the output image.
        border_percentage (float): Percentage of the larger dimension to add as a border.
        color (str): Color of the border.
    """
    try:
        with Image.open(image_path) as img:
            img = ImageOps.exif_transpose(img)
            width, height = img.size
            larger_dim = max(width, height)
            
            border_size = int(larger_dim * (border_percentage / 100))
            new_size = larger_dim + 2 * border_size
            
            new_img = Image.new("RGB", (new_size, new_size), color)
            
            paste_x = (new_size - width) // 2
            paste_y = (new_size - height) // 2
            
            new_img.paste(img, (paste_x, paste_y))
            
            os.makedirs(os.path.dirname(output_path), exist_ok=True)
            new_img.save(output_path, "JPEG")
    except Exception as e:
        print(f"Error processing {image_path}: {e}")

def process_directory(input_dir, output_dir, border_percentage, color):
    """
    Recursively processes all JPG images in a directory.

    Args:
        input_dir (str): Directory containing input images.
        output_dir (str): Directory to save output images.
        border_percentage (float): Percentage of the larger dimension to add as a border.
        color (str): Color of the border.
    """
    for root, _, files in os.walk(input_dir):
        for file in files:
            if file.lower().endswith(('.jpg', '.jpeg')):
                input_path = os.path.join(root, file)
                relative_path = os.path.relpath(input_path, input_dir)
                output_path = os.path.join(output_dir, relative_path)
                add_border(input_path, output_path, border_percentage, color)

def main():
    """
    Main function to parse arguments and process images.
    """
    parser = argparse.ArgumentParser(description="Add a border to JPG images and make them square.")
    parser.add_argument("input_path", help="Input image file or directory.")
    parser.add_argument("output_path", help="Output image file or directory.")
    parser.add_argument("--border_percentage", type=float, default=2.0,
                        help="Percentage of the larger dimension to add as a border on each side (default: 2.0).")
    parser.add_argument("--color", type=str, default="white",
                        help="Color of the border (default: white).")
    
    args = parser.parse_args()
    
    if os.path.isdir(args.input_path):
        process_directory(args.input_path, args.output_path, args.border_percentage, args.color)
    else:
        add_border(args.input_path, args.output_path, args.border_percentage, args.color)

if __name__ == "__main__":
    main()
