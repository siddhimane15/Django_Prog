





migration.CreateModel(
    name='Service',
    fields=[
        ('id', models.AutoField(auto_created=True, primary_key=True, serialize=False, verbose_name='ID')),
        ('service_icon', models.CharField(max_length=50)),
        ('service_title', models.CharField(max_length=50)),
        ('service_desc', models.TextField()),
    ],
),
]