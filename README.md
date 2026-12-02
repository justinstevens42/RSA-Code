# RSA-Code

[![Open in molab](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/justinstevens42/RSA-Code/blob/main/rsa_encryption.py/wasm?mode=read)

Interactive slides on **what RSA encryption is, and why it all comes down to factoring**,
built as a [marimo](https://marimo.io) notebook. The deck builds an RSA key by hand on the
toy key n = 33 = 3 × 11, shows why unlocking undoes locking, and then asks what it would
take to break a real 617-digit key.

1. **What is RSA?** The recipe on n = 33: Euler's totient as an animated grid, the
   Euclidean algorithm run backwards to find the private key, locking the message 4 into 31
   and unlocking it again, and why it works (Euler's theorem). Then build a toy key of your
   own and watch every message get scrambled and come back.
2. **Why does it all come down to factoring?** From the public key back to the secret, and
   back again (Vieta's formulas), the 1977 RSA-129 challenge, the factoring records up to
   September 2026's 270 digits, and a slider for how much more work 617 digits would take.
3. **What does all of this mean?** Fermat's method breaking a carelessly made 617-digit key
   live in your browser, keys that share a prime, quantum computers, and the switch to new
   standards.

The news on the slides (the November 2026 rumour, the records, NIST's dates) is as of
December 1, 2026.

## Run it in your browser

Click **Open in molab** above. It runs entirely in your browser (WebAssembly): nothing to
install and no account needed. It takes about 15 seconds to start. Use the arrow keys to
move between slides and reveal each step; the animated charts have their own **▶ Play**
buttons, and molab's full-screen button gives the slides more room.

## Run it on your computer

1. Install [uv](https://docs.astral.sh/uv/getting-started/installation/).
2. Download this repository (green **Code** button, then **Download ZIP**) or clone it.
3. In a terminal, from the repository folder:

   ```sh
   uvx marimo run --sandbox rsa_encryption.py
   ```

It opens in your browser as slides. The first run takes a minute while it installs its
packages into a throwaway environment; nothing is installed globally. To browse it as a
notebook instead (code hidden unless you click "Show code"):

```sh
uvx marimo edit --sandbox rsa_encryption.py
```

## Files

- `rsa_encryption.py`: the deck. Its slide layout and slide text sizes are stored inside
  the file, so the file works on its own, wherever it goes.
- `make_slides_layout.py`: rebuilds that layout after cells are added or removed (cells
  named `frag_*` appear one step at a time). Run `uv run python make_slides_layout.py`.

## Sources

- R. Rivest, A. Shamir, L. Adleman, "A Method for Obtaining Digital Signatures and
  Public-Key Cryptosystems" (1977/78). M. Rabin, MIT LCS/TR-212 (1979).
- RSA-129: M. Gardner, *Scientific American* (August 1977); D. Atkins, M. Graff,
  A. Lenstra, P. Leyland (1994).
- The 270-digit record: S. A. Weis, saweis.net/posts/rsa-896.html (September 2026).
- H. Böck, "Fermat Factorization in the Wild", Cryptology ePrint 2023/026;
  fermatattack.secvuln.info; CVE-2022-26320.
- N. Heninger, Z. Durumeric, E. Wustrow, J. A. Halderman, factorable.net.
- C. Gidney, "How to factor 2048 bit RSA integers with less than a million noisy qubits",
  [arXiv:2505.15917](https://arxiv.org/abs/2505.15917) (2025).
- NIST FIPS 203, 204, 205 (August 2024); NIST IR 8547.
- The math: J. Stevens, *Olympiad Number Theory*, 4th ed., Example 8.23.
