# Doc to PDF Converter

## Overview
The Doc to PDF Converter is a simple application that allows users to convert all `.docx` files in a specified input directory to PDF format. The application features a user-friendly interface that guides users through the process of selecting input and output directories.

## Features
- User-friendly UI for selecting directories
- Validates that the selected paths are directories
- Converts all `.docx` files in the input directory to PDF format
- Provides warnings for invalid selections

## Project Structure
```
doc-to-pdf-converter
├── src
│   ├── main.py          # Entry point of the application
│   ├── ui.py            # User interface logic
│   ├── converter.py      # Conversion logic for .docx to PDF
│   └── utils.py         # Utility functions for file operations
├── requirements.txt      # List of dependencies
├── setup.py              # Packaging information
└── README.md             # Project documentation
```

## Installation
1. Clone the repository:
   ```
   git clone <repository-url>
   cd doc-to-pdf-converter
   ```

2. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Download and install the SimSun font (or any other font that supports Chinese characters) and place the `SimSun.ttf` file in the same directory as the script.

## Usage
1. Run the application:
   ```
   python src/main.py
   ```

2. Follow the prompts in the user interface to select the input directory containing `.docx` files and the output directory where the converted PDF files will be saved.

3. Ensure that the selected paths are valid directories. The application will provide warnings if the selections are not directories.

## Packaging
To package the application into an executable file, run:
```
python setup.py build
```

## Contributing
Contributions are welcome! Please feel free to submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.