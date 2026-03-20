from PIL import Image
import numpy as np

def remove_background(image_path, output_path):
    img = Image.open(image_path).convert('RGBA')
    img_array = np.array(img)
    
    # 获取四个角的像素颜色作为背景色
    height, width = img_array.shape[:2]
    corners = [
        img_array[0, 0],      # 左上角
        img_array[0, width-1],   # 右上角
        img_array[height-1, 0],  # 左下角
        img_array[height-1, width-1]  # 右下角
    ]
    
    # 计算平均背景色
    avg_bg = np.mean(corners, axis=0).astype(int)
    print(f'平均背景色（RGBA）: {avg_bg}')
    
    # 设置容差
    tolerance = 30
    
    # 将背景设为透明
    for i in range(height):
        for j in range(width):
            r, g, b, a = img_array[i, j]
            
            # 检查是否接近背景色
            if (abs(r - avg_bg[0]) < tolerance and 
                abs(g - avg_bg[1]) < tolerance and 
                abs(b - avg_bg[2]) < tolerance):
                # 设置为透明
                img_array[i, j] = (255, 255, 255, 0)
    
    # 转换回图像
    result = Image.fromarray(img_array.astype(np.uint8))
    
    # 保存结果
    result.save(output_path)
    print(f'背景移除完成，保存到: {output_path}')

if __name__ == '__main__':
    input_path = 'images/lion-coloring.png'
    output_path = 'images/lion-coloring-transparent.png'
    
    remove_background(input_path, output_path)