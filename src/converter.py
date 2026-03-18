import os
import pythoncom
import win32com.client
import time
from tkinter import messagebox  # For prompting the user about overwriting
from multiprocessing import Pool

def get_word_application():
    """
    Detect and return the available Word application (Microsoft Word or WPS Office).
    """
    try:
        word = win32com.client.Dispatch("Kwps.Application")
        return word
    except Exception:
        try:
            word = win32com.client.Dispatch("Word.Application")
            return word
        except Exception:
            raise RuntimeError("No supported Word application found (Microsoft Word or WPS Office).")


def convert_single_file(args):
    input_dir, output_dir, doc_file = args
    pythoncom.CoInitialize()
    word = get_word_application()
    word.Visible = False

    doc_path = os.path.join(input_dir, doc_file)
    pdf_path = os.path.join(output_dir, f"{os.path.splitext(doc_file)[0]}.pdf")
    
    doc = None
    try:
        doc = word.Documents.Open(doc_path, ReadOnly=True)
        doc.SaveAs(pdf_path, FileFormat=17)  # 17 - PDF format
    except Exception as e:
        print(f"Failed to convert {doc_file}: {e}")
    finally:
        if doc is not None:
            try:
                doc.Close(False)
            except Exception as e_close:
                print(f"Failed closing {doc_file}: {e_close}")
        try:
            word.Quit()
        except Exception as e_quit:
            print(f"Failed Word.Quit: {e_quit}")
        pythoncom.CoUninitialize()

def convert_docs_to_pdf(input_dir, output_dir):
    # Check if input_dir is a directory
    if not os.path.isdir(input_dir):
        raise ValueError(f"{input_dir} is not a valid directory.")
    # Check if output_dir is a directory
    if not os.path.isdir(output_dir):
        raise ValueError(f"{output_dir} is not a valid directory.")

    # List all .doc and .docx files in the input directory
    doc_files = [f for f in os.listdir(input_dir) if f.endswith('.doc') or f.endswith('.docx')]

    with Pool() as pool:
        pool.map(convert_single_file, [(input_dir, output_dir, doc_file) for doc_file in doc_files])

    return len(doc_files)

# def convert_single_doc(input_dir, output_dir, file_name):
def convert_single_doc(word, doc_path, pdf_path):
    """
    Convert a single .doc or .docx file specified by file_name from input_dir to PDF in output_dir.
    Before conversion, checks if the output PDF exists; if it does, asks user whether to overwrite.
    """
    # if not os.path.isdir(input_dir):
    #     raise ValueError(f"{input_dir} is not a valid directory.")
    # if not os.path.isdir(output_dir):
    #     raise ValueError(f"{output_dir} is not a valid directory.")
    
    # doc_path = os.path.join(input_dir, file_name)
    # pdf_path = os.path.join(output_dir, f"{os.path.splitext(file_name)[0]}.pdf")
    file_name = os.path.basename(doc_path)
    # If the PDF already exists, prompt the user before overwriting
    if os.path.exists(pdf_path):
        answer = messagebox.askyesno("Overwrite Confirmation",
                                     f"The file {os.path.basename(pdf_path)} already exists.\nDo you want to overwrite it?")
        if not answer:
            raise Exception(f"Conversion skipped by user for {file_name} (PDF exists).")
        else:
            os.remove(pdf_path)

    # pythoncom.CoInitialize()
    # word = get_word_application()
    # word.Visible = False
    doc = None
    try:
        doc = word.Documents.Open(doc_path, ReadOnly=True)
        doc.SaveAs(pdf_path, FileFormat=17)  # 17 - PDF format
    finally:
        if doc is not None:
            try:
                doc.Close(False)
            except Exception as e_close:
                raise Exception(f"Failed closing {file_name}: {e_close}")
        # try:
        #     word.Quit()
        # except Exception as e_quit:
        #     print(f"Failed Word.Quit: {e_quit}")
        # pythoncom.CoUninitialize()
    return pdf_path