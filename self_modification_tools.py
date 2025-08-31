"""
Self-Modification Toolbox

This module provides a set of safe tools for the AI to interact with its
own source code and environment.
"""

import os
import subprocess
import tempfile
import shutil

class Toolbox:
    """A collection of safe methods for self-modification."""

    def __init__(self, project_root: str):
        """
        Initializes the Toolbox.

        Args:
            project_root: The absolute path to the project's root directory.
        """
        self.project_root = Path(project_root)
        print("   - Self-Modification Toolbox initialized.")

    def read_file(self, filepath: str) -> str:
        """
        Safely reads the content of a file within the project directory.

        Args:
            filepath: The relative path to the file from the project root.

        Returns:
            The content of the file as a string.

        Raises:
            ValueError: If the filepath is outside the project directory.
            FileNotFoundError: If the file does not exist.
        """
        full_path = self._get_safe_path(filepath)

        if not full_path.is_file():
            raise FileNotFoundError(f"File not found: {filepath}")

        with open(full_path, 'r', encoding='utf-8') as f:
            return f.read()

    def write_file(self, filepath: str, content: str) -> bool:
        """
        Safely writes content to a file within the project directory.
        This operation is atomic, using a temporary file.

        Args:
            filepath: The relative path to the file from the project root.
            content: The new content to write to the file.

        Returns:
            True if the write was successful, False otherwise.

        Raises:
            ValueError: If the filepath is outside the project directory.
        """
        full_path = self._get_safe_path(filepath)

        try:
            # Create a temporary file in the same directory
            temp_fd, temp_path = tempfile.mkstemp(dir=full_path.parent)

            with os.fdopen(temp_fd, 'w', encoding='utf-8') as temp_file:
                temp_file.write(content)

            # Atomically replace the original file with the temporary file
            shutil.move(temp_path, full_path)

            return True
        except Exception as e:
            print(f"Error writing file {filepath}: {e}")
            return False

    def list_files(self, directory: str = "") -> list:
        """
        Lists all files and directories under the given directory.

        Args:
            directory: The relative path to the directory from the project root.

        Returns:
            A list of file and directory names.

        Raises:
            ValueError: If the directory is outside the project directory.
        """
        full_path = self._get_safe_path(directory)

        if not full_path.is_dir():
            raise FileNotFoundError(f"Directory not found: {directory}")

        return os.listdir(full_path)

    def run_tests(self) -> dict:
        """
        Runs the pytest test suite and returns the results.

        Returns:
            A dictionary containing the test results (e.g., success, output).
        """
        try:
            # We assume pytest is installed in the environment
            result = subprocess.run(
                ['pytest'],
                cwd=self.project_root,
                capture_output=True,
                text=True,
                timeout=60 # 1 minute timeout
            )

            return {
                "success": result.returncode == 0,
                "return_code": result.returncode,
                "stdout": result.stdout,
                "stderr": result.stderr
            }
        except FileNotFoundError:
            return {"success": False, "error": "pytest not found. Please ensure it's installed."}
        except subprocess.TimeoutExpired:
            return {"success": False, "error": "Test run timed out."}
        except Exception as e:
            return {"success": False, "error": str(e)}

    def _get_safe_path(self, filepath: str) -> 'Path':
        """
        Resolves a relative path and ensures it's within the project root.
        This is a security measure to prevent directory traversal attacks.

        Args:
            filepath: The relative path from the user.

        Returns:
            A resolved, safe Path object.

        Raises:
            ValueError: If the resolved path is outside the project root.
        """
        # from pathlib import Path
        full_path = self.project_root.joinpath(filepath).resolve()

        if self.project_root not in full_path.parents and full_path != self.project_root:
            raise ValueError("File access is restricted to the project directory.")

        return full_path

if __name__ == '__main__':
    # Example usage for direct testing
    from pathlib import Path

    # Assume the project root is the current directory's parent
    # In a real scenario, this would be passed by the main application
    project_root_path = Path(__file__).parent.resolve()

    toolbox = Toolbox(project_root=str(project_root_path))

    print("--- Testing Toolbox ---")

    # Test list_files
    print("\n1. Testing list_files on root directory:")
    try:
        files = toolbox.list_files()
        print(f"   Success! Found {len(files)} files/dirs.")
    except Exception as e:
        print(f"   Failed: {e}")

    # Test read_file
    print("\n2. Testing read_file on a known file (README.md):")
    try:
        content = toolbox.read_file("README.md")
        print(f"   Success! Read {len(content)} characters.")
    except Exception as e:
        print(f"   Failed: {e}")

    # Test write_file
    print("\n3. Testing write_file with a temporary file:")
    test_file = "toolbox_test.txt"
    try:
        success = toolbox.write_file(test_file, "This is a test from the toolbox.")
        if success:
            print("   Success! Wrote to test file.")
            content = toolbox.read_file(test_file)
            print(f"   Read back: '{content}'")
            # Clean up
            os.remove(project_root_path / test_file)
            print("   Cleaned up test file.")
        else:
            print("   Failed to write file.")
    except Exception as e:
        print(f"   Failed: {e}")

    # Test run_tests
    print("\n4. Testing run_tests:")
    try:
        results = toolbox.run_tests()
        print(f"   Success: {results['success']}")
        print(f"   Return Code: {results['return_code']}")
        if results.get("stdout"):
            print(f"   Stdout:\n{results['stdout']}")
        if results.get("stderr"):
            print(f"   Stderr:\n{results['stderr']}")
    except Exception as e:
        print(f"   Failed: {e}")
