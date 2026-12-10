# AppsUpdateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**name** | **str** |  | [optional] 
**tagline** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**homepage_url** | **str** | https, on a public host. | [optional] 
**widget_url** | **str** | Framed on pages that connect the app. Omit for an API-only app. | [optional] 
**redirect_uris** | **List[str]** | Matched exactly. Public clients may also use http://127.0.0.1:&lt;port&gt; or com.example.app:/callback. | [optional] 
**category** | **str** |  | [optional] 
**scopes** | **List[str]** | Catalogue scopes the app will ask creators for. | [optional] 

## Example

```python
from linkyhub_api.models.apps_update_request import AppsUpdateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AppsUpdateRequest from a JSON string
apps_update_request_instance = AppsUpdateRequest.from_json(json)
# print the JSON string representation of the object
print(AppsUpdateRequest.to_json())

# convert the object into a dict
apps_update_request_dict = apps_update_request_instance.to_dict()
# create an instance of AppsUpdateRequest from a dict
apps_update_request_from_dict = AppsUpdateRequest.from_dict(apps_update_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


