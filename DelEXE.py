import os
import sys

def remove_executable_extensions():
    """删除可执行文件的后缀"""
    
    # 支持的可执行文件格式
    executable_extensions = ['.exe', '.com', '.bat', '.cmd', '.msi']
    
    current_dir = os.getcwd()
    print(f"当前目录: {current_dir}")
    
    # 查找所有可执行文件
    executable_files = []
    for file in os.listdir(current_dir):
        if os.path.isfile(file):
            ext = os.path.splitext(file)[1].lower()
            if ext in executable_extensions:
                executable_files.append(file)
    
    if not executable_files:
        print("未找到任何可执行文件")
        return
    
    print(f"找到 {len(executable_files)} 个可执行文件:")
    for file in executable_files:
        print(f"  - {file}")
    
    # 选择操作模式
    print("\n选择操作模式:")
    print("1. 删除所有可执行文件的后缀")
    print("2. 仅删除 .exe 文件的后缀")
    
    choice = input("请选择 (1 或 2): ").strip()
    
    if choice == "2":
        # 仅处理 .exe 文件
        files_to_rename = [f for f in executable_files if f.lower().endswith('.exe')]
    else:
        # 处理所有可执行文件
        files_to_rename = executable_files
    
    if not files_to_rename:
        print("没有符合条件的文件")
        return
    
    print(f"\n将要删除后缀的 {len(files_to_rename)} 个文件:")
    for file in files_to_rename:
        new_name = os.path.splitext(file)[0]
        print(f"  - {file} -> {new_name}")
    
    confirm = input("\n确定要删除这些文件的后缀吗？(y/n): ").strip().lower()
    if confirm != 'y':
        print("操作已取消")
        return
    
    # 执行重命名
    success_count = 0
    skipped_files = []
    for file in files_to_rename:
        try:
            base_name = os.path.splitext(file)[0]  # 去掉扩展名
            
            # 检查新文件名是否已存在
            if os.path.exists(base_name):
                skipped_files.append((file, base_name))
                print(f"✗ 文件 {base_name} 已存在，跳过 {file}")
                continue
                
            os.rename(file, base_name)
            print(f"✓ 重命名: {file} -> {base_name}")
            success_count += 1
        except Exception as e:
            print(f"✗ 重命名 {file} 失败: {e}")
    
    # 显示跳过文件的可选处理
    if skipped_files:
        print(f"\n跳过了 {len(skipped_files)} 个文件（目标文件已存在）")
        rename_choice = input("是否要为这些文件添加后缀以避免冲突？(y/n): ").strip().lower()
        if rename_choice == 'y':
            for original_file, base_name in skipped_files:
                try:
                    counter = 1
                    new_name = f"{base_name}_{counter}"
                    while os.path.exists(new_name):
                        counter += 1
                        new_name = f"{base_name}_{counter}"
                    
                    os.rename(original_file, new_name)
                    print(f"✓ 重命名: {original_file} -> {new_name}")
                    success_count += 1
                except Exception as e:
                    print(f"✗ 重命名 {original_file} 失败: {e}")
    
    print(f"\n操作完成！成功重命名 {success_count} 个文件")

if __name__ == "__main__":
    remove_executable_extensions()