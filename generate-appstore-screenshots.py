import os
import argparse
from PIL import Image

def create_output_directory(output_dir):
    """Create the output directory if it doesn't exist"""
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

def resize_image(input_path, output_path, target_width, target_height):
    """Resize the image to the target dimensions in contain mode"""
    with Image.open(input_path) as img:
        # Calculate the ratio to maintain proportions (contain mode)
        ratio = min(target_width / img.width, target_height / img.height)
        new_size = (int(img.width * ratio), int(img.height * ratio))
        
        # Resize the image
        resized_img = img.resize(new_size, Image.Resampling.LANCZOS)
        
        # Create a new image with black background
        final_img = Image.new('RGB', (target_width, target_height), 'black')
        
        # Calculate the position to center the image
        x = (target_width - new_size[0]) // 2
        y = (target_height - new_size[1]) // 2
        
        # Paste the resized image onto the black background
        final_img.paste(resized_img, (x, y))
        
        # Save the final image
        final_img.save(output_path, quality=100)

def main():
    """Main function"""
    parser = argparse.ArgumentParser(description='Resize images to specified dimensions')
    parser.add_argument('--width', type=int, required=True, help='Target width in pixels')
    parser.add_argument('--height', type=int, required=True, help='Target height in pixels')
    parser.add_argument('--input-dir', type=str, default='original-files', help='Input directory (default: original-files)')
    
    args = parser.parse_args()
    
    output_dir = f"output-files/{args.width}x{args.height}"
    create_output_directory(output_dir)
    
    # Loop through files in the input directory
    for filename in os.listdir(args.input_dir):
        if filename.lower().endswith(('.png', '.jpg', '.jpeg')):
            input_path = os.path.join(args.input_dir, filename)
            output_path = os.path.join(output_dir, filename)
            
            print(f"processing {filename}...")
            resize_image(input_path, output_path, args.width, args.height)
            print(f"image saved in {output_path}")

if __name__ == "__main__":
    main()
