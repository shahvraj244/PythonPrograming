class PathUtils:
    @staticmethod
    def get_extension(filename):
        """Return te file extension (including.)"""
        return filename[filename.rfind("."):] if "." in filename else ""
        
    
    ### TODO
    #static get_directory- extracts directory path
    #static get_baseline - extracts the file or direcotry name
    @staticmethod
    def get_directory(filepath):
        """Extracts the directory path from a filepath."""
        sep = "/" if "/" in filepath else "\\"
        idx = filepath.rfind(sep)
        return filepath[:idx] if idx != -1 else ""

    @staticmethod
    def get_baseline(filepath):
        """Extracts the file or directory name from a filepath."""
        sep = "/" if "/" in filepath else "\\"
        idx = filepath.rfind(sep)
        return filepath[idx + 1:] if idx != -1 else filepath

#Usage
print(PathUtils.get_extension("1.txt"))
print(PathUtils.get_extension("image.img"))
print(PathUtils.get_extension("file"))