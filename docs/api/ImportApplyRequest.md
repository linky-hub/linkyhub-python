# ImportApplyRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**links** | [**List[ImportApplyRequestLinksInner]**](ImportApplyRequestLinksInner.md) |  | 
**replace_existing** | **bool** |  | 
**include_socials** | **bool** |  | [optional] 
**socials** | [**List[ImportApplyRequestSocialsInner]**](ImportApplyRequestSocialsInner.md) |  | [optional] 
**include_theme** | **bool** |  | [optional] 
**theme** | [**ImportApplyRequestTheme**](ImportApplyRequestTheme.md) |  | [optional] 
**hide_imported_links** | **bool** |  | [optional] 

## Example

```python
from linkyhub_api.models.import_apply_request import ImportApplyRequest

# TODO update the JSON string below
json = "{}"
# create an instance of ImportApplyRequest from a JSON string
import_apply_request_instance = ImportApplyRequest.from_json(json)
# print the JSON string representation of the object
print(ImportApplyRequest.to_json())

# convert the object into a dict
import_apply_request_dict = import_apply_request_instance.to_dict()
# create an instance of ImportApplyRequest from a dict
import_apply_request_from_dict = ImportApplyRequest.from_dict(import_apply_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


