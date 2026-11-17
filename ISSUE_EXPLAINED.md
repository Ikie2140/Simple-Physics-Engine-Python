# What is wrong with `mainMenu.py`?

## Short version

The file has no syntax error. The main problem is a missing method, so the
program fails while creating the window:

```text
AttributeError: 'mainMenu' object has no attribute 'show_frame'
```

There is also a second error that appears after the first one is fixed:

```text
AttributeError: module 'tkinter' has no attribute 'x'
```

## What happens when the program starts?

The last part of [`mainMenu.py`](mainMenu.py) creates a `mainMenu` object and
starts Tkinter's event loop:

```python
testObj = mainMenu()
testObj.mainloop()
```

During `mainMenu.__init__`, the program:

1. Creates the main window.
2. Creates a container frame.
3. Creates `MainPage`, `SidePage`, and `CompletionScreen`.
4. Stores those pages in `self.frames`.
5. Calls `self.show_frame(MainPage)` to display the first page.

The problem is that `show_frame` is never defined inside `mainMenu`. The
constructor therefore stops at that call. The window cannot finish starting,
and none of the page buttons can work yet.

## The first fix

Add a method to `mainMenu` that raises the requested frame to the front:

```python
def show_frame(self, page_class):
    frame = self.frames[page_class]
    frame.tkraise()
```

This works with the existing setup because all three page frames are placed in
the same grid cell (`row=0`, `column=0`). They are stacked on top of each
other, and `tkraise()` selects which one is visible.

## The second fix

In `SidePage`, the button currently contains:

```python
switch_window_button.pack(side="bottom", fill=tk.x)
```

Tkinter's fill constant is `tk.X`, with an uppercase `X`. Python is
case-sensitive, and `tkinter` does not provide `tk.x`.

Change it to:

```python
switch_window_button.pack(side="bottom", fill=tk.X)
```

This error is reached only after the missing `show_frame` problem has been
fixed and the user navigates to the side page.

## Minimal corrected section

The relevant part of `mainMenu` should look like this:

```python
class mainMenu(tk.Tk):
    def __init__(self, *args, **kwargs):
        tk.Tk.__init__(self, *args, **kwargs)
        self.wm_title("Test Application")

        container = tk.Frame(self, height=400, width=600)
        container.pack(side="top", fill="both", expand=True)
        container.grid_rowconfigure(0, weight=1)
        container.grid_columnconfigure(0, weight=1)

        self.frames = {}
        for F in (MainPage, SidePage, CompletionScreen):
            frame = F(container, self)
            self.frames[F] = frame
            frame.grid(row=0, column=0, sticky="nsew")

        self.show_frame(MainPage)

    def show_frame(self, page_class):
        frame = self.frames[page_class]
        frame.tkraise()
```

And the `SidePage` button should use `fill=tk.X`.

## Things that are not the main issue

- The file passes syntax checking; indentation and spacing are not what causes
  the startup failure.
- `ttk.Button` is valid for the completion-screen button.
- The pages are intentionally all placed in one grid position so they can be
  switched with `tkraise()`.
- The class name `mainMenu` is unconventional; `MainMenu` would be clearer,
  but changing its capitalization is not required to make the program run.
