# -*- coding: utf-8 -*-
"""
CAJ/KDH/NH 批量转换程序 - GUI 版本
基于 caj2pdf 项目，支持批量转换知网 CAJ、KDH、NH 格式文件为 PDF
"""

import os
import sys
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
from pathlib import Path
import threading
import queue
from datetime import datetime

from cajparser import CAJParser

# 支持的文件扩展名
SUPPORTED_EXTENSIONS = {'.caj', '.kdh', '.nh'}


class BatchConverter:
    """批量转换器核心类"""

    def __init__(self, log_callback=None, progress_callback=None):
        self.log_callback = log_callback
        self.progress_callback = progress_callback

    def log(self, message):
        """发送日志消息"""
        if self.log_callback:
            self.log_callback(message)

    def update_progress(self, current, total):
        """更新进度"""
        if self.progress_callback:
            self.progress_callback(current, total)

    def find_files(self, directory, recursive=True):
        """查找指定目录下所有支持的文件"""
        files = []
        directory = Path(directory)

        if recursive:
            pattern = '**/*'
        else:
            pattern = '*'

        for file_path in directory.glob(pattern):
            if file_path.is_file() and file_path.suffix.lower() in SUPPORTED_EXTENSIONS:
                files.append(file_path)

        return sorted(files)

    def convert_file(self, input_path, output_path=None, delete_original=False, skip_existing=False):
        """转换单个文件"""
        input_path = Path(input_path)

        if output_path is None:
            output_path = input_path.with_suffix('.pdf')
        elif isinstance(output_path, str):
            output_path = Path(output_path)

        # 检查输出文件是否已存在
        if output_path.exists():
            if skip_existing:
                self.log(f"[跳过] {output_path.name} 已存在")
                return True, str(output_path)
            else:
                self.log(f"  [警告] {output_path.name} 已存在，将被覆盖")

        try:
            self.log(f"[处理] {input_path.name} -> {output_path.name}")

            # 使用 CAJParser 进行转换
            parser = CAJParser(str(input_path))
            parser.convert(str(output_path))

            # 验证输出文件是否成功创建
            if not output_path.exists():
                self.log(f"  [错误] 转换后输出文件不存在")
                return False, "转换失败：输出文件未创建"

            # 删除原始文件（如果指定）
            if delete_original:
                try:
                    os.remove(input_path)
                    self.log(f"  [已删除] {input_path.name}")
                except OSError as e:
                    self.log(f"  [警告] 删除原文件失败：{str(e)}")

            self.log(f"  [成功] 转换完成")
            return True, str(output_path)

        except SystemExit as e:
            self.log(f"  [错误] {str(e)}")
            return False, str(e)
        except Exception as e:
            self.log(f"  [错误] {str(e)}")
            return False, str(e)

    def batch_convert(self, files, delete_original=False, skip_existing=False):
        """批量转换文件列表"""
        total = len(files)
        success_count = 0
        fail_count = 0
        skip_count = 0
        results = []

        for i, file_path in enumerate(files):
            # 检查是否应该停止
            if hasattr(self, 'should_stop') and self.should_stop:
                self.log(f"\n[中断] 用户取消转换，已处理 {i}/{total} 个文件")
                break

            self.update_progress(i + 1, total)
            success, result = self.convert_file(file_path, delete_original=delete_original, skip_existing=skip_existing)

            if success:
                if result and "已存在" in result:
                    skip_count += 1
                else:
                    success_count += 1
            else:
                fail_count += 1

            results.append({
                'file': str(file_path),
                'success': success,
                'result': result
            })

        self.log(f"\n[完成] 总计：{total} 个文件，成功：{success_count}，跳过：{skip_count}，失败：{fail_count}")
        return results


class ConverterGUI:
    """转换程序 GUI 界面"""

    def __init__(self, root):
        self.root = root
        self.root.title("CAJ/KDH/NH 批量转换程序")
        self.root.geometry("800x600")
        self.root.minsize(600, 400)

        # 队列用于线程间通信
        self.log_queue = queue.Queue()
        self.progress_queue = queue.Queue()

        # 转换器
        self.converter = BatchConverter(
            log_callback=self._log_message,
            progress_callback=self._update_progress
        )

        # 转换线程
        self.conversion_thread = None
        self.should_stop = False

        self._setup_ui()
        self._start_log_processor()

    def _setup_ui(self):
        """设置 UI 界面"""
        # 主框架
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 配置网格权重
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(5, weight=1)

        # === 目录选择区域 ===
        dir_frame = ttk.LabelFrame(main_frame, text="源目录", padding="5")
        dir_frame.grid(row=0, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        dir_frame.columnconfigure(0, weight=1)

        self.dir_var = tk.StringVar()
        dir_entry = ttk.Entry(dir_frame, textvariable=self.dir_var)
        dir_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 10))

        browse_btn = ttk.Button(dir_frame, text="浏览...", command=self._browse_directory)
        browse_btn.grid(row=0, column=1)

        # === 选项区域 ===
        option_frame = ttk.LabelFrame(main_frame, text="选项", padding="5")
        option_frame.grid(row=1, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        self.recursive_var = tk.BooleanVar(value=True)
        recursive_check = ttk.Checkbutton(
            option_frame,
            text="递归搜索子目录",
            variable=self.recursive_var
        )
        recursive_check.grid(row=0, column=0, padx=(0, 20))

        self.delete_var = tk.BooleanVar(value=False)
        delete_check = ttk.Checkbutton(
            option_frame,
            text="转换后删除原始文件",
            variable=self.delete_var
        )
        delete_check.grid(row=0, column=1, padx=(0, 20))

        self.skip_existing_var = tk.BooleanVar(value=False)
        skip_existing_check = ttk.Checkbutton(
            option_frame,
            text="跳过已存在的 PDF 文件",
            variable=self.skip_existing_var
        )
        skip_existing_check.grid(row=0, column=2, padx=(0, 20))

        # === 文件列表区域 ===
        list_frame = ttk.LabelFrame(main_frame, text="文件列表", padding="5")
        list_frame.grid(row=2, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        list_frame.columnconfigure(0, weight=1)
        list_frame.rowconfigure(0, weight=1)

        # 创建带滚动条的文件列表
        list_container = ttk.Frame(list_frame)
        list_container.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        list_container.columnconfigure(0, weight=1)
        list_container.rowconfigure(0, weight=1)

        self.file_listbox = tk.Listbox(
            list_container,
            height=6,
            selectmode=tk.EXTENDED
        )
        self.file_listbox.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        list_scrollbar = ttk.Scrollbar(
            list_container,
            orient=tk.VERTICAL,
            command=self.file_listbox.yview
        )
        list_scrollbar.grid(row=0, column=1, sticky=(tk.N, tk.S))
        self.file_listbox.configure(yscrollcommand=list_scrollbar.set)

        # 文件列表统计
        self.file_count_var = tk.StringVar(value="找到 0 个文件")
        file_count_label = ttk.Label(list_frame, textvariable=self.file_count_var)
        file_count_label.grid(row=1, column=0, sticky=tk.W, pady=(5, 0))

        # === 进度区域 ===
        progress_frame = ttk.LabelFrame(main_frame, text="进度", padding="5")
        progress_frame.grid(row=3, column=0, sticky=(tk.W, tk.E), pady=(0, 10))
        progress_frame.columnconfigure(0, weight=1)

        self.progress_var = tk.IntVar()
        self.progress_bar = ttk.Progressbar(
            progress_frame,
            variable=self.progress_var,
            maximum=100,
            mode='determinate'
        )
        self.progress_bar.grid(row=0, column=0, sticky=(tk.W, tk.E))

        self.progress_label = ttk.Label(progress_frame, text="就绪")
        self.progress_label.grid(row=1, column=0, sticky=tk.W)

        # === 日志区域 ===
        log_frame = ttk.LabelFrame(main_frame, text="日志", padding="5")
        log_frame.grid(row=5, column=0, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        log_frame.columnconfigure(0, weight=1)
        log_frame.rowconfigure(0, weight=1)

        self.log_text = scrolledtext.ScrolledText(
            log_frame,
            height=10,
            wrap=tk.WORD,
            state=tk.DISABLED
        )
        self.log_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

        # 配置日志文本标签颜色
        self.log_text.tag_configure("info", foreground="black")
        self.log_text.tag_configure("success", foreground="green")
        self.log_text.tag_configure("error", foreground="red")
        self.log_text.tag_configure("warning", foreground="orange")

        # === 按钮区域 ===
        btn_frame = ttk.Frame(main_frame)
        btn_frame.grid(row=4, column=0, sticky=(tk.W, tk.E), pady=(0, 10))

        self.scan_btn = ttk.Button(btn_frame, text="扫描文件", command=self._scan_files)
        self.scan_btn.grid(row=0, column=0, padx=(0, 10))

        self.convert_btn = ttk.Button(btn_frame, text="开始转换", command=self._start_conversion)
        self.convert_btn.grid(row=0, column=1, padx=(0, 10))
        self.convert_btn.state(['disabled'])

        self.stop_btn = ttk.Button(btn_frame, text="停止", command=self._stop_conversion)
        self.stop_btn.grid(row=0, column=2, padx=(0, 10))
        self.stop_btn.state(['disabled'])

        self.clear_btn = ttk.Button(btn_frame, text="清空日志", command=self._clear_log)
        self.clear_btn.grid(row=0, column=3)

    def _browse_directory(self):
        """浏览选择目录"""
        directory = filedialog.askdirectory(title="选择源目录")
        if directory:
            self.dir_var.set(directory)

    def _scan_files(self):
        """扫描文件"""
        directory = self.dir_var.get().strip()

        if not directory:
            messagebox.showwarning("警告", "请先选择源目录")
            return

        if not os.path.isdir(directory):
            messagebox.showerror("错误", f"目录不存在：{directory}")
            return

        # 清空现有列表
        self.file_listbox.delete(0, tk.END)

        # 扫描文件
        recursive = self.recursive_var.get()
        files = self.converter.find_files(directory, recursive=recursive)

        # 更新列表
        for file_path in files:
            self.file_listbox.insert(tk.END, str(file_path))

        self.file_count_var.set(f"找到 {len(files)} 个文件")

        if files:
            self.convert_btn.state(['!disabled'])
        else:
            self.convert_btn.state(['disabled'])
            messagebox.showinfo("提示", "未找到支持的的文件（.caj, .kdh, .nh）")

    def _start_conversion(self):
        """开始转换"""
        # 获取文件列表
        files = []
        for i in range(self.file_listbox.size()):
            files.append(self.file_listbox.get(i))

        if not files:
            messagebox.showwarning("警告", "没有可转换的文件")
            return

        # 重置停止标志
        self.should_stop = False

        # 禁用按钮
        self.scan_btn.state(['disabled'])
        self.convert_btn.state(['disabled'])
        self.stop_btn.state(['!disabled'])

        # 获取选项
        delete_original = self.delete_var.get()
        skip_existing = self.skip_existing_var.get()

        # 启动转换线程
        self.conversion_thread = threading.Thread(
            target=self._run_conversion,
            args=(files, delete_original, skip_existing),
            daemon=True
        )
        self.conversion_thread.start()

    def _run_conversion(self, files, delete_original, skip_existing):
        """运行转换（在后台线程）"""
        self.converter.batch_convert(files, delete_original=delete_original, skip_existing=skip_existing)

        # 转换完成，通知主线程
        self.progress_queue.put(('done', None))

    def _stop_conversion(self):
        """停止转换"""
        if messagebox.askyesno("确认停止", "确定要停止转换吗？\n当前正在处理的文件会完成，但后续文件将不再处理。"):
            self.should_stop = True
            self.log("\n[用户操作] 请求停止转换...")

    def _clear_log(self):
        """清空日志"""
        self.log_text.configure(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.configure(state=tk.DISABLED)

    def _log_message(self, message):
        """记录日志（线程安全）"""
        self.log_queue.put(('log', message))

    def _update_progress(self, current, total):
        """更新进度（线程安全）"""
        # 防止除零错误
        if total <= 0:
            return
        self.progress_queue.put(('progress', (current, total)))

    def _start_log_processor(self):
        """启动日志处理器"""
        self._process_log_queue()

    def _process_log_queue(self):
        """处理日志队列（在主线程中运行）"""
        try:
            while True:
                # 处理日志消息
                try:
                    msg_type, msg_data = self.log_queue.get_nowait()
                    if msg_type == 'log':
                        self._append_log(msg_data)
                except queue.Empty:
                    break

            # 处理进度消息
            try:
                while True:
                    msg_type, msg_data = self.progress_queue.get_nowait()
                    if msg_type == 'progress':
                        current, total = msg_data
                        percent = int((current / total) * 100)
                        self.progress_var.set(percent)
                        self.progress_label.config(text=f"进度：{current}/{total} ({percent}%)")
                    elif msg_type == 'done':
                        self._conversion_done()
            except queue.Empty:
                pass

        except Exception as e:
            self._append_log(f"[系统错误] {str(e)}", "error")

        # 继续处理
        self.root.after(100, self._process_log_queue)

    def _append_log(self, message, tag="info"):
        """追加日志"""
        self.log_text.configure(state=tk.NORMAL)

        # 添加时间戳
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.insert(tk.END, f"[{timestamp}] {message}\n", tag)

        # 自动滚动到底部
        self.log_text.see(tk.END)
        self.log_text.configure(state=tk.DISABLED)

    def _conversion_done(self):
        """转换完成"""
        self.scan_btn.state(['!disabled'])
        self.convert_btn.state(['!disabled'])
        self.stop_btn.state(['disabled'])
        self.progress_var.set(100)
        self.progress_label.config(text="转换完成")

        # 重置停止标志
        self.should_stop = False

        # 显示完成对话框
        messagebox.showinfo("完成", "批量转换已完成！")


def check_mutool():
    """检查 mutool 是否可用"""
    import subprocess
    try:
        result = subprocess.run(['mutool', '-v'], capture_output=True, text=True)
        return result.returncode == 0
    except FileNotFoundError:
        return False
    except Exception:
        return False


def main():
    """主函数"""
    # 检查 mutool
    if not check_mutool():
        print("警告：未找到 mutool 命令，部分功能可能无法正常工作。")
        print("请确保 mutool 已安装并添加到系统 PATH 中。")

    # 创建 GUI
    root = tk.Tk()

    # 设置样式
    style = ttk.Style()
    if sys.platform == 'win32':
        style.theme_use('vista')
    elif sys.platform == 'darwin':
        style.theme_use('aqua')
    else:
        style.theme_use('clam')

    app = ConverterGUI(root)
    root.mainloop()


if __name__ == '__main__':
    main()
