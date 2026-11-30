import django.core.validators
from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("styles", "0019_style_style_types"),
    ]

    operations = [
        migrations.AlterField(
            model_name="style",
            name="file",
            field=models.FileField(
                help_text="Upload a QGIS Style (.xml) or a Color Palette (.gpl) file. The filesize must be less than 5MB.",
                upload_to="styles/%Y",
                validators=[
                    django.core.validators.FileExtensionValidator(
                        allowed_extensions=["xml", "gpl"]
                    )
                ],
                verbose_name="Style file",
            ),
        ),
        migrations.AlterField(
            model_name="style",
            name="name",
            field=models.CharField(
                help_text="A unique name for this style. If a style with the same name already exists, a random string will be appended.",
                max_length=256,
                unique=True,
                verbose_name="Name",
            ),
        ),
        migrations.AlterField(
            model_name="style",
            name="thumbnail_image",
            field=models.ImageField(
                blank=True,
                help_text="Please upload an image that represents this style. The image should be square when uploaded. Max size is 2MB.",
                null=True,
                upload_to="styles/%Y",
                verbose_name="Thumbnail",
            ),
        ),
    ]
