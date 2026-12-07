# DSCI 572: Supervised Learning II

Quarto book for the eight-lecture UBC Master of Data Science course. Building on DSCI 571, the course explores how models learn parameters through optimization, then develops neural networks and image models using Python, NumPy, and PyTorch.

## Course scope

The course covers floating-point arithmetic and numerical reliability, gradient descent and its variants, neural networks and backpropagation, convolutional neural networks, transfer learning, and an introduction to object detection models such as YOLO.

Readers should have experience with Python and NumPy and be familiar with supervised learning, training and test data, model evaluation, and overfitting. See the [preface](index.qmd) and [course learning objectives](learning-objectives.qmd) for more detail.

## Local use

Install Quarto and uv, then create the Python environment from the repository root:

```bash
uv sync
```

The project uses Python 3.12, as specified in `.python-version`. Select the project environment when opening notebooks, and use `book/` as the notebook working directory so that relative imports and data paths resolve.

Preview or build the book from the repository root:

```bash
uv run quarto preview
uv run quarto render
```

To execute and render Chapter 1 explicitly:

```bash
uv run quarto render book/01_floating-point-numbers.ipynb --execute
```

Rendering notebooks without `--execute` uses their saved outputs; it does not verify that the code still runs. HTML builds are written to `_book/`.

## Adaptation status

The book is being adapted from lecture notebooks into textbook chapters. The current navigation in `_quarto.yml` includes the preface, course learning objectives, and the first four lecture chapters:

1. [Floating-Point Numbers](book/01_floating-point-numbers.ipynb)
2. [Gradient Descent](book/02_gradient-descent.ipynb)
3. [Stochastic Gradient Descent and Introduction to Neural Networks](book/03_sgd-intro-to-nn.ipynb)
4. [PyTorch and Neural Networks, Part 1](book/04_pytorch-neural-networks-pt1.ipynb)

Chapter 1 has been revised into textbook form, with worked examples, optional derivations, and exercise solutions. Later lecture notebooks and appendices are present in `book/` but are not yet included in the book navigation. The remaining chapters and inherited DSCI 571 project metadata still need review.

## Publishing

The workflow in `.github/workflows/publish.yml` renders the Quarto book and deploys `_book/` directly to GitHub Pages on pushes to `main`. It can also be run manually from the Actions tab. Notebook cells are not re-executed during publishing; update their saved outputs before committing changes that affect results.

In the repository’s **Settings → Pages → Build and deployment**, set **Source** to **GitHub Actions**. Serving the source files from `main` instead displays the README through Jekyll rather than the rendered book. No `gh-pages` branch is required by this workflow.

## Acknowledgments and licenses

Author credits, acknowledgments, and license notices are in [the preface](index.qmd). Instructional material is licensed under CC BY 4.0, and example software is licensed under the MIT license, except where otherwise noted.
