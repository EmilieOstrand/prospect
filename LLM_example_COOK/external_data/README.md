# Official research data

Notebook `00_prepare_official_data.ipynb` can attempt to download the public 4TU archive for dataset UUID:

`a6333b17-bab2-476f-a636-61244b5c6f9e`

The paper cites version 1 (`10.4121/a6333b17-bab2-476f-a636-61244b5c6f9e.v1`). The stable UUID currently resolves to a later version that retains the study materials. When automatic retrieval is unavailable, download the archive manually from the DOI record and place the ZIP file or extracted folder here.

The archive is large, about 270 MB. It is intentionally excluded from the project bundle and from Git by `.gitignore`.

Notebook 00 scans tabular CSV, Excel, JSON and SQLite files. Excalibur/ANDURYL `.dtt` and `.rls` files are listed as candidates; they can be opened with ANDURYL when the numerical tables are not also provided in a standard format.
