from setuptools import setup, find_packages

setup(
    name='doc-to-pdf-converter',
    version='0.1',
    packages=find_packages(where='src'),
    package_dir={'': 'src'},
    entry_points={
        'console_scripts': [
            'doc-to-pdf-converter=main:main',  # Assuming main function is defined in main.py
        ],
    },
    install_requires=[
        'python-docx',  # For handling .doc files
        'pypdf',        # For PDF handling
        'tkinter',      # For UI
        'pypandoc',     # For converting .doc to .pdf
        'fpdf',         # For PDF generation
    ],
    author='Jwei Ma',
    author_email='... ...',
    description='A simple tool to convert .doc files to PDF format.',
    license='MIT',
    url='https://......',  # Replace with your repository URL
)