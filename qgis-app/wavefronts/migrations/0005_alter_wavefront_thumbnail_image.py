from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ("wavefronts", "0004_wavefront_glb_file"),
    ]

    operations = [
        migrations.AlterField(
            model_name="wavefront",
            name="thumbnail_image",
            field=models.ImageField(
                help_text="Please upload an image that demonstrate this 3D Model. Max size is 2MB.",
                upload_to="wavefronts",
                verbose_name="Thumbnail",
            ),
        ),
    ]
