# what is pip in python ?

1. pip stands for **python install package**
2. pip is inbuilt install with python 
3. pip are used to install some external module in python using **python -m pip install package-name**
4. pip are used to create a virtual environment in python also.

   **pip commands are ...**

   ```
   python -m pip install package-name
   or
   python -m pip install package-name==2.5.0
   or
   python -m pip install --upgrade  package-name
   or
   python -m pip uninstall package-name 
   or
   python -m pip package list
   or
   python -m pip show  package-name
   or
   python -m pip  package-name and version
   or
   python -m pip --version
   
   
   ```

# installing packages 

**packages list**

```
python -m pip  list

Package                      Version
---------------------------- -----------
alembic                      1.20.1
altair                       6.2.2
altgraph                     0.17.5
annotated-doc                0.0.6
annotated-types              0.8.0
anyio                        4.14.2
argon2-cffi                  25.1.0
argon2-cffi-bindings         25.1.0
arrow                        1.4.0
asttokens                    3.0.2
async-lru                    2.3.0
attrs                        26.1.0
Automat                      25.4.16
babel                        2.18.0
bcrypt                       5.0.0
beautifulsoup4               4.15.0
bleach                       6.4.0
blinker                      1.9.0
brotli                       1.2.0
certifi                      2026.7.22
cffi                         2.1.0
charset-normalizer           3.4.9
click                        8.4.2
colorama                     0.4.6
comm                         0.2.3
constantly                   23.10.4
contourpy                    1.3.3
cryptography                 50.0.0
cssselect                    1.5.0
cycler                       0.12.1
DateTime                     6.0
debugpy                      1.8.21
decorator                    5.2.1
defusedxml                   0.7.1
Deprecated                   3.0.1
distlib                      0.4.3
distro                       1.9.0
dnspython                    2.9.2
dotenv                       0.9.9
email-validator              2.4.0
et_xmlfile                   2.0.0
executing                    2.2.1
fastapi                      0.163.1
fastjsonschema               2.22.1
filelock                     3.32.3
fonttools                    4.64.0
fqdn                         1.5.1
fsspec                       2025.12.0
google-ai-generativelanguage 0.6.15
google-api-core              2.25.2
google-api-python-client     2.190.0
google-auth                  2.58.0
google-auth-httplib2         0.3.0
google-genai                 2.24.0
google-generativeai          0.8.6
googleapis-common-protos     1.72.0
grpcio                       1.78.0
grpcio-status                1.71.2
h11                          0.16.0
httpcore                     1.0.9
httplib2                     0.31.2
httptools                    0.8.0
httpx                        0.28.1
huggingface-hub              0.36.0
hyperlink                    21.0.0
idna                         3.18
Incremental                  24.11.0
iniconfig                    2.3.1
ipykernel                    7.3.0
ipython                      9.16.1
ipython_pygments_lexers      1.1.1
ipywidgets                   8.1.9
isoduration                  20.11.0
itemadapter                  0.13.1
itemloaders                  1.4.0
itsdangerous                 2.2.0
jedi                         0.20.0
Jinja2                       3.1.6
jiter                        0.12.0
jmespath                     1.1.0
json5                        0.15.0
jsonpointer                  3.1.1
jsonschema                   4.26.0
jsonschema-specifications    2025.9.1
jupyter                      1.1.1
jupyter_builder              1.2.1
jupyter_client               8.9.1
jupyter-console              6.6.3
jupyter_core                 5.9.1
jupyter-events               0.12.1
jupyter-lsp                  2.3.1
jupyter_server               2.20.0
jupyter_server_terminals     0.5.4
jupyterlab                   4.6.2
jupyterlab_pygments          0.3.0
jupyterlab_server            2.28.0
jupyterlab_widgets           3.0.17
kiwisolver                   1.5.1
lark                         1.3.1
limits                       5.8.0
lxml                         6.1.2
Mako                         1.4.3
markdown-it-py               4.2.0
MarkupSafe                   3.0.3
matplotlib                   3.11.1
matplotlib-inline            0.2.2
mdurl                        0.1.2
mistune                      3.3.4
mpmath                       1.3.0
mysql                        0.0.3
mysql-connector              2.2.9
mysql-connector-python       26.7.0
mysqlclient                  2.2.8
narwhals                     2.24.0
nbclient                     0.11.0
nbconvert                    7.17.1
nbformat                     5.10.4
nest-asyncio                 1.6.0
nest-asyncio2                1.7.2
networkx                     3.6
notebook                     7.6.1
notebook_shim                0.2.4
numpy                        2.5.1
openai                       2.9.0
openpyxl                     3.1.5
opentelemetry-api            1.45.2
outcome                      1.3.0.post0
packaging                    26.2
pandas                       3.0.5
pandocfilters                1.5.1
parsel                       1.11.0
parso                        0.8.7
pefile                       2024.8.26
pillow                       12.3.0
pip                          26.3
platformdirs                 4.11.0
pluggy                       1.7.0
prometheus_client            0.26.0
prompt_toolkit               3.0.53
Protego                      0.6.2
proto-plus                   1.27.1
protobuf                     7.35.1
psutil                       7.2.2
pure_eval                    0.2.3
pyarrow                      24.0.0
pyasn1                       0.6.2
pyasn1_modules               0.4.2
pycparser                    3.0
pydantic                     2.13.4
pydantic_core                2.46.4
pydantic-settings            2.16.3
pydeck                       0.9.3
PyDispatcher                 2.0.7
Pygments                     2.20.0
pyinstaller                  6.22.3
pyinstaller-hooks-contrib    2026.7
PyJWT                        2.15.1
PyMySQL                      1.2.4
pyOpenSSL                    26.4.0
pyparsing                    3.3.2
pypdf                        7.1.1
PySocks                      1.7.1
pytest                       9.2.0
python-dateutil              2.9.0.post0
python-discovery             1.5.3
python-dotenv                1.2.2
python-json-logger           4.1.0
python-multipart             0.0.32
pytz                         2025.2
pywin32-ctypes               0.2.3
pywinpty                     3.0.5
PyYAML                       6.0.3
pyzmq                        27.1.0
queuelib                     1.9.0
referencing                  0.37.0
regex                        2025.11.3
reportlab                    4.4.10
requests                     2.34.2
requests-file                3.0.1
rfc3339-validator            0.1.4
rfc3986-validator            0.1.1
rfc3987-syntax               1.1.0
rich                         15.0.0
rpds-py                      2026.6.3
safetensors                  0.7.0
Scrapy                       2.18.0
seaborn                      0.13.2
selenium                     4.47.0
Send2Trash                   2.1.0
service-identity             26.1.0
setuptools                   80.9.0
six                          1.17.0
slowapi                      0.1.10
sniffio                      1.3.1
sortedcontainers             2.4.0
soupsieve                    2.9.1
SQLAlchemy                   2.1.8
stack-data                   0.6.3
starlette                    1.3.1
streamlit                    1.61.1
sympy                        1.14.0
tenacity                     9.1.4
terminado                    0.18.1
tinycss2                     1.5.1
tk                           0.1.0
tldextract                   5.3.2
tokenizers                   0.22.1
toml                         0.10.2
torch                        2.9.1
tornado                      6.5.7
tqdm                         4.67.1
traitlets                    5.16.1
transformers                 4.57.3
trio                         0.34.0
trio-websocket               0.12.2
ttkbootstrap                 2.2.3
Twisted                      26.4.0
typing_extensions            4.16.0
typing-inspection            0.4.2
tzdata                       2026.3
uri-template                 1.3.0
uritemplate                  4.2.0
urllib3                      2.7.0
uvicorn                      0.52.1
virtualenv                   21.7.5
VirtualEnvironment           0.1.2
w3lib                        2.4.1
watchdog                     6.0.0
watchfiles                   1.3.0
wcwidth                      0.8.2
webcolors                    25.10.0
webencodings                 0.5.1
websocket-client             1.9.0
websockets                   16.1.1
widgetsnbextension           4.0.16
wrapt                        2.5.2
wsproto                      1.3.2
xlrd                         2.0.2
zope.interface               8.6

```

# using vertual environment

**setup a venv**

```
python -m pip instal virtualenvironment
python -m venv matplotlib-app
cd matplotlib
\Scripts\activate
or 
deactivate

```
