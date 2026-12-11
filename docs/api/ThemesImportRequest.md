# ThemesImportRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**document** | [**ThemesImportRequestDocument**](ThemesImportRequestDocument.md) |  | 
**include_blocks** | **bool** |  | [optional] 
**to_draft** | **bool** |  | [optional] 
**dry_run** | **bool** | Validate only. | [optional] 

## Example

```python
from linkyhub_api.models.themes_import_request import ThemesImportRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ThemesImportRequest from a JSON string
themes_import_request_instance = ThemesImportRequest.from_json(json)
# print the JSON string representation of the object
print(ThemesImportRequest.to_json())

# convert the object into a dict
themes_import_request_dict = themes_import_request_instance.to_dict()
# create an instance of ThemesImportRequest from a dict
themes_import_request_from_dict = ThemesImportRequest.from_dict(themes_import_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


