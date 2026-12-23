import os
from django.core.exceptions import ValidationError


def _validate_file(file_obj, valid_extensions, max_size, extension_error, size_error):
    """Validate uploaded file extension and size against allowed limits."""
    ext = os.path.splitext(file_obj.name)[1]
    if ext.lower() not in valid_extensions:
        raise ValidationError(extension_error)
    if file_obj.size > max_size:
        raise ValidationError(size_error)
    return file_obj


def validate_file_extension_video(self):
    """ This function is an amalgamation of two validations,
    file size validation, file type validation, anf file extension validation"""
    return _validate_file(
        self,
        ['.mp4', '.mov', '.avi', '.wmv', '.mkv', '.3gp'],
        52428800,  # 50MB
        'Unsupported file extension, please upload a file with a '
        'valid extension ie: mp4, mov, avi, or wmv',
        "The maximum file size that can be uploaded is 50MB",
    )


def validate_file_extension_image(self):
    """ This function is an amalgamation of two validations,
        file size validation, file type validation, anf file extension validation"""
    return _validate_file(
        self,
        ['.jpg', '.jpeg', '.png'],
        1048576,  # 1 MB
        'Unsupported file extension, please upload a file '
        'with a valid extension, ie: jpg, jpeg, png, gif ',
        "File size should not be more than 1 MB.",
    )


def validate_file_extension_image_and_video(self):
    return _validate_file(
        self,
        ['.jpg', '.jpeg', '.png', '.gif', '.mp4', '.mov', '.avi', '.wmv', '.mkv', '.3gp'],
        52428800,  # 50MB
        'Unsupported file extension, please upload a file '
        'with a valid extension, ie: jpg, jpeg, png, gif ',
        "The maximum file size that can be uploaded is 50MB",
    )


def validate_file_extension_subtitle(self):
    return _validate_file(
        self,
        ['.srt'],
        52428800,  # 50MB
        'Unsupported file extension, please upload a file '
        'with a valid extension, ie: srt ',
        "The maximum file size that can be uploaded is 50MB",
    )


def validate_file_extension_pdf(self):
    return _validate_file(
        self,
        ['.pdf'],
        52428800,  # 50MB
        'Unsupported file extension, please upload a file '
        'with a valid extension, ie: pdf ',
        "The maximum file size that can be uploaded is 50MB",
    )
