# ThemesImportRequestDocument


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**format** | **object** |  | 
**version** | **object** |  | 
**name** | **str** |  | [optional] 
**exported_at** | **datetime** |  | [optional] 
**theme** | [**PagesThemeRequestTheme**](PagesThemeRequestTheme.md) |  | 
**blocks** | [**List[ThemesImportRequestDocumentBlocksInner]**](ThemesImportRequestDocumentBlocksInner.md) |  | [optional] 
**translations** | [**List[DraftsSaveRequestTranslationsInner]**](DraftsSaveRequestTranslationsInner.md) | Name, bio and SEO per language; block text travels on each block’s locales. | [optional] 

## Example

```python
from linkyhub_api.models.themes_import_request_document import ThemesImportRequestDocument

# TODO update the JSON string below
json = "{}"
# create an instance of ThemesImportRequestDocument from a JSON string
themes_import_request_document_instance = ThemesImportRequestDocument.from_json(json)
# print the JSON string representation of the object
print(ThemesImportRequestDocument.to_json())

# convert the object into a dict
themes_import_request_document_dict = themes_import_request_document_instance.to_dict()
# create an instance of ThemesImportRequestDocument from a dict
themes_import_request_document_from_dict = ThemesImportRequestDocument.from_dict(themes_import_request_document_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


