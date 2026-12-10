# AppsCreateRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**slug** | **str** | Lowercase letters, numbers and single hyphens. Fixed once registered. | 
**name** | **str** |  | 
**tagline** | **str** |  | [optional] 
**description** | **str** |  | [optional] 
**homepage_url** | **str** | https, on a public host. | 
**widget_url** | **str** | Framed on pages that connect the app. Omit for an API-only app. | [optional] 
**redirect_uris** | **List[str]** | Matched exactly. Public clients may also use http://127.0.0.1:&lt;port&gt; or com.example.app:/callback. | 
**category** | **str** |  | [optional] 
**scopes** | **List[str]** | Catalogue scopes the app will ask creators for. | 
**is_public** | **bool** | No secret: mobile, desktop and CLI apps (PKCE and the device flow). Fixed once registered. | [optional] 
**accept_terms** | **object** |  | 

## Example

```python
from linkyhub_api.models.apps_create_request import AppsCreateRequest

# TODO update the JSON string below
json = "{}"
# create an instance of AppsCreateRequest from a JSON string
apps_create_request_instance = AppsCreateRequest.from_json(json)
# print the JSON string representation of the object
print(AppsCreateRequest.to_json())

# convert the object into a dict
apps_create_request_dict = apps_create_request_instance.to_dict()
# create an instance of AppsCreateRequest from a dict
apps_create_request_from_dict = AppsCreateRequest.from_dict(apps_create_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


