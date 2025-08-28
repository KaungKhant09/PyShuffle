# PyShuffle

PyShuffle is a pair of Python programs for encrypting and decrypting text messages using a reproducible substitution cipher. At its core, the program shuffles a standard set of characters based on an integer **seed**. This means that as long as you use the same seed, you can consistently encrypt and decrypt a message.

-----

### How It Works

The program takes a piece of text and a **seed**—a simple number you choose—and uses that number to generate a unique, shuffled character set.

  * **To encrypt:** The program finds each letter in your plain text and replaces it with its corresponding letter from the shuffled set.
  * **To decrypt:** The program reverses the process, finding each letter in the encrypted message and replacing it with its original, unshuffled counterpart.

The included character set contains: all standard punctuation, digits, uppercase and lowercase English letters, and the space character.

-----

### Choose Your Version

PyShuffle gives you two ways to encrypt and decrypt your messages.

#### 1\. Command-Line Interface (CLI)

This version is perfect for quick, no-frills use directly from your terminal. It's a single file, **`encryption_decryption_program.py`**, with no extra dependencies.

To use it, just run the file:

```bash
python encryption_decryption_program.py
```

Then, follow the prompts to enter your seed and text.

#### 2\. Graphical User Interface (GUI)

For a more user-friendly experience, the **`PyShuffle.py`** file provides a clean and simple interface. This version requires the **PyQt5** library.

**Getting Started**

1.  First, install the necessary library:
    ```bash
    pip install PyQt5
    ```
2.  Then, run the program from your terminal:
    ```bash
    python PyShuffle.py
    ```

Enter your seed and text, select your mode, and hit "Submit." The result will appear instantly.