Expose typed static, dynamic, and drive-cycle solver results through the generated
converted-result endpoint using the ConceptEV API 0.2.231 schema.

Converted results now provide generated model attributes and ``to_dict()`` rather
than storing every result field in ``additional_properties``.
