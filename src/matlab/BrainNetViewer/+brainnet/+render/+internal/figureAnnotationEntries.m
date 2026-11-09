function entries=figureAnnotationEntries(prepared,options)
%FIGUREANNOTATIONENTRIES Describe Node/Edge bars without touching geometry.
% Surface retains its own switch and bottom strip, as in Desktop/Web.
entries=struct('name',{},'map',{},'limits',{},'labels',{});
image=options.section('image');
if image.show_colorbar && prepared.NodeCount>0
node=options.section('node'); edge=options.section('edge');
switch string(node.color_mode)
    case "mapped"
        [map,limits,labels]=mappedEntry(prepared.NodeModules,node.color_limits,node.colormap,256,false);
        add('Node',map,limits,labels);
    case {"modular","custom"}
        labels=unique(prepared.NodeModules,'sorted');
        add('Module',moduleMap(labels,node.colormap),[0 max(1,numel(labels)-1)],compose('%g',labels));
    case "threshold"
        add('Node',[node.color_low;node.color_high],[0 1], ...
            [string(sprintf('Module <= %g',node.color_threshold));string(sprintf('Module > %g',node.color_threshold))]);
end
if prepared.EdgeCount>0
switch string(edge.color_mode)
    case "mapped"
        values=prepared.EdgeValues;
        if string(edge.mapped_value_mode)=="absolute", values=abs(values); end
        [map,limits,labels]=mappedEntry(values,edge.color_limits,edge.colormap,64,true);
        add('Edge',map,limits,labels);
    case "threshold"
        basis='Value';if string(edge.threshold_value_mode)=="absolute",basis='Absolute value';end
        add('Edge',[edge.color_low;edge.color_high],[0 1], ...
            [string(sprintf('%s <= %g',basis,edge.color_threshold));string(sprintf('%s > %g',basis,edge.color_threshold))]);
    case "length"
        add('Edge',[edge.color_low;edge.color_high],[0 1], ...
            [string(sprintf('Length < %g',edge.length_threshold));string(sprintf('Length >= %g',edge.length_threshold))]);
    case "node-module"
        labels=unique(prepared.NodeModules,'sorted');
        add('Edge',[moduleMap(labels,node.colormap);edge.inter_module_color], ...
            [0 numel(labels)],[compose('Module %g',labels);"Between modules"]);
    case "custom"
        labels=edge.custom_color.indices(:);
        add('Edge',brainnet.core.CustomEdgeColors.palette(edge.colormap,numel(labels)), ...
            [0 max(1,numel(labels)-1)],compose('%g',labels));
end
end
end
roi=options.section('roi');
if roi.show_legend && ~isempty(prepared.RoiMeshes)
    meshes=prepared.RoiMeshes;
    add('ROI',vertcat(meshes.color),[0 max(1,numel(meshes)-1)],compose('ROI %g',[meshes.label].'));
end
    function add(name,map,limits,labels)
        entries(end+1)=struct('name',name,'map',map,'limits',limits,'labels',{string(labels(:))});
    end
end

function [map,limits,labels]=mappedEntry(values,requested,name,count,edge)
[~,limits,status]=brainnet.render.internal.mappedDomain(values,requested);
map=brainnet.core.Colormap.sample(name,count);labels=strings(0,1);
if status=="constant"
    if edge,map=map(end,:);else,map=map(1,:);end
    labels=string(sprintf('%g (constant)',limits(1)));
end
end

function colors=moduleMap(labels,map)
if isnumeric(map)
    colors=map(1+mod((0:numel(labels)-1),size(map,1)),:);
else
    colors=brainnet.core.Colormap.sample(map,max(2,numel(labels)));
    colors=colors(1:numel(labels),:);
end
end
