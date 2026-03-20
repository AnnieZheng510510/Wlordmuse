from PIL import Image
import numpy as np

def restore_original(transparent_path, output_path):
    # 打开透明版本图片
    img = Image.open(transparent_path).convert('RGBA')
    img_array = np.array(img)
    
    # 创建白色背景
    white_background = np.ones((img_array.shape[0], img_array.shape[1], 3), dtype=np.uint8) * 255
    
    # 将透明图片合成到白色背景上
    for i in range(img_array.shape[0]):
        for j in range(img_array.shape[1]):
            if img_array[i, j, 3] > 0:  # 如果像素不透明
                white_background[i, j] = img_array[i, j, :3]
    
    # 转换回PIL图像
    result_img = Image.fromarray(white_background)
    
    # 保存结果
    result_img.save(output_path)
    print(f'Original image restored from transparent version and saved to: {output_path}')

if __name__ == '__main__':
    transparent_path = 'images/lion-coloring-transparent.png'
    output_path = 'images/lion-coloring.png'
    
    restore_original(transparent_path, output_path)
    print('Image restoration completed!')
