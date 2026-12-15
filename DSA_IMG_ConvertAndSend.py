#%%
import girder_client
from pathlib import Path
import subprocess, json, os, sys #these are imported for use in future development
from bioio_conversion.converters import OmeZarrConverter 

#%% INPUTS
## INPUTS
# api_key = '2W5KhEylRQOOwiPTcqd15pNX1C3CYyGM0sTFS8es'
api_key = 'EEhjZaWos2HoGIwPHiWpBo4qJTPIJcZWZJmHNmIs' #dev server
# collectionFolder = '672d0f569df45645cd1f2cc9'# for qptiff
collectionFolder = '6aa9a324acf0079a54bda1f3' #for the tma stuff "test again"
# filename = '1shNT_001_Scan1.er.qptiff'
filename = 'Cress_P2_9c_MCC2004_ME-BreastCa_1_[1-C].tif'
# localPath = Path(r'C:\Users\4485193\Desktop\data\QPathData\AkoyaScans\Aditi_8.14.26\preAddImages\1shNT_001_Scan1.er.qptiff')
localPath = Path(r"C:\Users\4485193\Desktop\data\QPathData\AkoyaScans\Aditi_8.14.26\preAddImages\Cress_P2_9c_MCC2004_ME-BreastCa_1_[1-C].tif - resolution #1.tif")

#%% GIRDER CLIENT CALLS
## GIRDER CLIENT CALLS

# gc = girder_client.GirderClient(apiUrl = f'https://dsa.moffitt.org/api/v1')
gc = girder_client.GirderClient(apiUrl = f'http://cbioportalstg:8080/api/v1') #this is dev env
gc.authenticate(apiKey = api_key)

#%% CHECK FILE TYPE AND CONVERT TO OME.TIFF
## CHECK FILETYPE AND CONVERT TO OME.TIFF

fileType = localPath.suffix

if fileType not in ['.ome.tif', '.ome.tiff']:

    #Specify the path to bfconvert.bat and java.exe
    bfConvert = Path(r'C:\Users\4485193\Desktop\DSAScripts\bftools\bfconvert.bat')
    java = r"C://Program Files (x86)//Common Files//Oracle//Java//java8path//java.exe"
    env = os.environ.copy()
    env['PATH'] = java + env['PATH'] #include java in the environment

    print(f'File type {fileType} is not supported. Converting to OME-TIFF using bfconvert...')
    omeTiffPath = localPath.with_suffix('.ome.tif')

    cmd = [
        # '''
        # these are troubleshooting commands to check if java is working
        
        # java,
        # "-version",
        # "--help"
        # # '''
        # # "cmd",
        # # "/c",
        str(bfConvert),
        # "-version",
        "-noflat",
        # # ""
        "-bigtiff",
        str(localPath),
        str(omeTiffPath)
    ]

    t = subprocess.run(
        cmd, 
        cwd= os.getcwd(),
        env = env,
        capture_output=True,
        text=True)

    
    print(t.returncode)
    print(t.stdout)
    print(t.stderr)
    print(f'File converted to {omeTiffPath}')

#%% SEND TO DSA
## SEND TO DSA

metaData = {'name': str(omeTiffPath),
              'PI': 'Aditi Shridhar',
              'Project': 'NSG KP Y3',
              'Sample': '1shNT_001_Scan1',
              'ScanType': 'IF',}

result = gc.uploadFileToFolder(
    folderId=collectionFolder,
    filepath=str(omeTiffPath),
    # metadata=metaData
)
# gc.upload(str(omeTiffPath), collectionFolder)