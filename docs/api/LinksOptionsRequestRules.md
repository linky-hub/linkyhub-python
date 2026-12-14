# LinksOptionsRequestRules


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**ios_url** | **str** |  | [optional] 
**android_url** | **str** |  | [optional] 
**desktop_url** | **str** |  | [optional] 
**geo_urls** | [**List[LinksOptionsRequestRulesGeoUrlsInner]**](LinksOptionsRequestRulesGeoUrlsInner.md) |  | [optional] 
**app_open** | **str** |  | [optional] 
**app_open_label** | **str** |  | [optional] 
**app_web_label** | **str** |  | [optional] 

## Example

```python
from linkyhub_api.models.links_options_request_rules import LinksOptionsRequestRules

# TODO update the JSON string below
json = "{}"
# create an instance of LinksOptionsRequestRules from a JSON string
links_options_request_rules_instance = LinksOptionsRequestRules.from_json(json)
# print the JSON string representation of the object
print(LinksOptionsRequestRules.to_json())

# convert the object into a dict
links_options_request_rules_dict = links_options_request_rules_instance.to_dict()
# create an instance of LinksOptionsRequestRules from a dict
links_options_request_rules_from_dict = LinksOptionsRequestRules.from_dict(links_options_request_rules_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


