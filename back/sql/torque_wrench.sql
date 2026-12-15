insert into public.certificate_templates
    (code, name, document_type, description, default_method, default_frequency_months, requires_hydraulic_chart)
values
    ('torque_wrench', 'Torquímetro de zafe', 'Certificado de Ensayo de Fuerza',
     'Registro de rango máximo y puntos de corte del torquímetro de zafe.',
     'Se aplica fuerza controlada según el rango de trabajo y se verifica el comportamiento del elemento bajo ensayo.',
     12, false)
on conflict (code) do nothing;
