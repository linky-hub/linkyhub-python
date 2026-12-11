# ThemesImportRequestDocumentBlocksInner


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**key** | **str** | Stable name from a page spec; unique per page. | [optional] 
**type** | **str** |  | 
**settings** | **object** |  | [optional] 
**style** | [**DraftsSaveRequestBlocksInnerStyle**](DraftsSaveRequestBlocksInnerStyle.md) |  | [optional] 
**hidden** | **bool** |  | [optional] 
**locales** | **Dict[str, object]** | By language: this block’s translation override (text, swapped media, list items, _hidden). Omitted keeps what the live page has. | [optional] 

## Example

```python
from linkyhub_api.models.themes_import_request_document_blocks_inner import ThemesImportRequestDocumentBlocksInner

# TODO update the JSON string below
json = "{}"
# create an instance of ThemesImportRequestDocumentBlocksInner from a JSON string
themes_import_request_document_blocks_inner_instance = ThemesImportRequestDocumentBlocksInner.from_json(json)
# print the JSON string representation of the object
print(ThemesImportRequestDocumentBlocksInner.to_json())

# convert the object into a dict
themes_import_request_document_blocks_inner_dict = themes_import_request_document_blocks_inner_instance.to_dict()
# create an instance of ThemesImportRequestDocumentBlocksInner from a dict
themes_import_request_document_blocks_inner_from_dict = ThemesImportRequestDocumentBlocksInner.from_dict(themes_import_request_document_blocks_inner_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


