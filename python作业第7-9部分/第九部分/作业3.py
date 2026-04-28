# ============================================================================
# 作业三：文件操作异常处理 - 安全读写文件
# ============================================================================
#
# 任务描述：
# 编写一个程序，实现安全的文件操作功能：
# 1. 编写一个read_file_safe函数
#    - 接收文件名作为参数
#    - 尝试读取文件内容
#    - 使用try-except处理FileNotFoundError（文件不存在）
#    - 使用try-except处理PermissionError（权限不足）
#    - 使用try-except处理UnicodeDecodeError（编码错误）
#    - 使用finally确保资源清理
#    - 返回文件内容，如果出错返回None
# 2. 编写一个write_file_safe函数
#    - 接收文件名和内容作为参数
#    - 尝试写入文件
#    - 处理可能的异常
#    - 返回是否成功
# 3. 编写一个copy_file_safe函数
#    - 接收源文件名和目标文件名
#    - 尝试复制文件内容
#    - 使用异常处理确保操作安全
# 4. 在主程序中测试这些函数
#
# 要求：
# - 使用with语句打开文件
# - 捕获具体的异常类型
# - 提供有意义的错误信息
# - 使用finally进行资源清理
# - 添加适当的注释
import os

def read_file_safe(file: str | os.PathLike) -> list[str]:
    try:
        with open(file, "r", encoding="utf-8") as f:
            return f.readlines()  
    except FileNotFoundError:
        print(" 文件没找到")
    except PermissionError:
        print(" 权限不足")
    except UnicodeDecodeError:
        print(" 编码错误，请确保文件是 UTF-8 编码")
    finally:
        print(f"{file}已清理")
    return []  

def write_file_safe(file: str | os.PathLike, content:str) -> bool:
    try:
        with open(file, "w", encoding="utf-8") as f:
            f.write(content)
        return True
    except FileNotFoundError:
        print(f" 错误: 目标目录不存在，无法创建 '{file}'。")
    except PermissionError:
        print(f" 错误: 权限不足，无法写入文件 '{file}'。")
    except Exception as e:
        print(f" 写入失败: {e}")
    finally:
        print(f" finally 执行: 写入操作资源已清理 '{file}'。")
        
    return False

def copy_file_safe(src: str, dst: str) -> bool:
    try:
        with open(src, "rb") as f1:
            data = f1.read()
        with open(dst, "wb") as f2:
            f2.write(data)
        print(f"成功复制:'{src} -> {dst}")
        return True
    except FileNotFoundError:
        print(f" 错误: 源文件 '{src}' 不存在或目标路径无效。")
    except PermissionError:
        print(f" 错误: 权限不足，无法读取 '{src}' 或写入 '{dst}'。")
    except Exception as e:
        print(f" 复制失败: {e}")
    finally:
        print(f" finally 执行: 文件复制操作资源已清理。")
        
    return False

def main():
    """主程序：依次测试读取、写入、复制及异常处理"""

    test_write = "test_output.txt"
    test_copy = "test_output_copy.txt"

    print("="*50)
    print(" 作业三：文件安全操作测试")
    print("="*50 + "\n")

    # 1. 测试写入
    print(" [1] 测试写入文件...")
    success = write_file_safe(test_write, "Hello, Python!\n这是一段安全的文件写入测试。")
    if success:
        print(f" 写入成功: {test_write}\n")

    # 2. 测试读取
    print(" [2] 测试读取文件...")
    content = read_file_safe(test_write)
    if content is not None:
        print(f" 读取内容:\n{content}\n")

    # 3. 测试复制
    print(" [3] 测试复制文件...")
    copy_file_safe(test_write, test_copy)
    print()

    # 4. 测试异常场景
    print("  [4] 触发异常处理...")
    read_file_safe("不存在的文件.txt")  # 触发 FileNotFoundError
    print()

    # 清理测试文件
    # print(" 清理测试环境...")
    # for fname in [test_write, test_copy]:
    #     if os.path.exists(fname):
    #         os.remove(fname)
    #         print(f"  已删除: {fname}")

    print("\n" + "="*50)
    print(" 测试全部完成。")
    print("="*50)


if __name__ == "__main__":
    main()