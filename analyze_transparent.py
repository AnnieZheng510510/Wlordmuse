from PIL import Image
import numpy as np

def analyze_transparent_image(image_path):
    img = Image.open(image_path).convert('RGBA')
    img_array = np.array(img)
    
    print(f'图片尺寸: {img_array.shape}')
    print(f'图片模式: {img.mode}')
    
    # 统计颜色分布
    unique_colors = {}
    for row in img_array:
        for pixel in row:
            color = tuple(pixel)
            if color in unique_colors:
                unique_colors[color] += 1
            else:
                unique_colors[color] = 1
    
    print(f'\n唯一颜色数量: {len(unique_colors)}')
    print(f'\n颜色分布（前15种）:')
    sorted_colors = sorted(unique_colors.items(), key=lambda x: x[1], reverse=True)
    for i, (color, count) in enumerate(sorted_colors[:15]):
        percentage = (count / (img_array.shape[0] * img_array.shape[1])) * 100
        print(f'{i+1}. {color}: {count} 像素 ({percentage:.2f}%)')
    
    # 检查透明像素
    transparent_count = sum(1 for row in img_array for pixel in row if pixel[3] == 0)
    total_pixels = img_array.shape[0] * img_array.shape[1]
    transparent_percentage = (transparent_count / total_pixels) * 100
    
    print(f'\n透明像素数: {transparent_count}')
    print(f'透明像素占比: {transparent_percentage:.2f}%')

if __name__ == '__main__':
    analyze_transparent_image('images/lion-coloring-transparent.png')