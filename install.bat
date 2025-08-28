set INSTALL_DIR=C:\Workspace\bizom_sixer
set CHROME_DRIVER_ZIP=chromedriver-win64.zip
mkdir %INSTALL_DIR%
cd %INSTALL_DIR%
pip install selenium python-dotenv

curl -o %CHROME_DRIVER_ZIP% https://storage.googleapis.com/chrome-for-testing-public/139.0.7258.154/win64/chromedriver-win64.zip
tar -xf %CHROME_DRIVER_ZIP% -C %INSTALL_DIR%
REM setx PATH "%PATH%;%INSTALL_DIR%" /m   
