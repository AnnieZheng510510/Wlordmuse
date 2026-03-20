from PIL import Image
import numpy as np

def analyze_image(image_path):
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
    print(f'\n颜色分布（前10种）:')
    sorted_colors = sorted(unique_colors.items(), key=lambda x: x[1], reverse=True)
    for i, (color, count) in enumerate(sorted_colors[:10]):
        percentage = (count / (img_array.shape[0] * img_array.shape[1])) * 100
        print(f'{i+1}. {color}: {count} 像素 ({percentage:.2f}%)')
    
    # 检查是否有纯白色和纯黑色
    has_white = (255, 255, 255, 0) in unique_colors or (255, 255, 255, 255) in unique_colors
    has_black = (0, 0, 0, 255) in unique_colors or (0, 0, 0, 0) in unique_colors
    
    print(f'\n是否有纯白色（透明）: {has_white}')
    print(f'是否有纯黑色（不透明）: {has_black}')

if __name__ == '__main__':
    analyze_image('images/lion-coloring-line.png')