from PIL import Image
import numpy as np

def analyze_colors(image_path):
    img = Image.open(image_path).convert('RGB')
    img_array = np.array(img)
    
    # 获取四个角的像素颜色
    height, width = img_array.shape[:2]
    corners = [
        img_array[0, 0],      # 左上角
        img_array[0, width-1],   # 右上角
        img_array[height-1, 0],  # 左下角
        img_array[height-1, width-1]  # 右下角
    ]
    
    print('四个角的颜色（RGB）:')
    for i, color in enumerate(corners):
        print(f'角{i+1}: {color}')
    
    # 计算平均背景色
    avg_bg = np.mean(corners, axis=0).astype(int)
    print(f'\n平均背景色（RGB）: {avg_bg}')
    print(f'平均背景色（Hex）: #{avg_bg[0]:02X}{avg_bg[1]:02X}{avg_bg[2]:02X}')
    
    # 小程序背景色
    app_bg = np.array([249, 244, 232])  # #F9F4E8
    print(f'\n小程序背景色（RGB）: {app_bg}')
    print(f'小程序背景色（Hex）: #F9F4E8')
    
    # 计算颜色差异
    diff = np.abs(avg_bg - app_bg)
    print(f'\n颜色差异: {diff}')
    print(f'总差异: {np.sum(diff)}')

if __name__ == '__main__':
    analyze_colors('images/lion-coloring.png')