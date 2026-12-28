class ToolchainInfo:
    def __init__(self, cmake_cxx_compiler : str, cmake_c_compiler : str, cmake_sys_root : str, cmake_toolchain_file : str):
        self.cmake_cxx_compiler : str = cmake_cxx_compiler
        self.cmake_c_compiler : str = cmake_c_compiler
        self.cmake_sys_root : str = cmake_sys_root
        self.cmake_toolchain_file : str = cmake_toolchain_file