from PIL import Image
from PIL.ExifTags import TAGS, GPSTAGS


def get_exif_info(image_name):
    """Extracts EXIF (Exchangeable Image File Format) and GPS information from an image.

    :param image_name: The name or path of the image file to extract EXIF data from
    :type image_name: str
    :return: A tuple containing two dictionaries: the full EXIF data and the GPS-specific data
    :rtype: tuple
    """

    img = Image.open(image_name)
    enc_exif = img.getexif()
    dec_exif = dict()
    for tag, val in enc_exif.items():
        dec_exif[TAGS.get(tag, tag)] = val
    gps_data = dict()
    for gtag, gval in dec_exif["GPSInfo"].items():
        gps_data[GPSTAGS.get(gtag, gtag)] = gval
    return dec_exif, gps_data
