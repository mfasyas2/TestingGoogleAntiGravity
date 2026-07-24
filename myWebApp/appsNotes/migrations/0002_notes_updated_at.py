# Generated manually for updated_at field

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('appsNotes', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='notes',
            name='updated_at',
            field=models.DateTimeField(blank=True, null=True),
        ),
    ]
