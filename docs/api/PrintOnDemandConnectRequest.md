# PrintOnDemandConnectRequest


## Properties

Name | Type | Description | Notes
------------ | ------------- | ------------- | -------------
**provider** | **str** |  | 
**api_key** | **str** |  | 

## Example

```python
from linkyhub_api.models.print_on_demand_connect_request import PrintOnDemandConnectRequest

# TODO update the JSON string below
json = "{}"
# create an instance of PrintOnDemandConnectRequest from a JSON string
print_on_demand_connect_request_instance = PrintOnDemandConnectRequest.from_json(json)
# print the JSON string representation of the object
print(PrintOnDemandConnectRequest.to_json())

# convert the object into a dict
print_on_demand_connect_request_dict = print_on_demand_connect_request_instance.to_dict()
# create an instance of PrintOnDemandConnectRequest from a dict
print_on_demand_connect_request_from_dict = PrintOnDemandConnectRequest.from_dict(print_on_demand_connect_request_dict)
```
[[Back to Model list]](../README.md#documentation-for-models) [[Back to API list]](../README.md#documentation-for-api-endpoints) [[Back to README]](../README.md)


