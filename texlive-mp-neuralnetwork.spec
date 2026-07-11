%global tl_name mp-neuralnetwork
%global tl_revision 73627

Name:		texlive-%{tl_name}
Epoch:		1
Version:	0.1
Release:	%{tl_revision}.1
Summary:	Drawing artificial neural networks with MetaPost and METAOBJ
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/graphics/metapost/contrib/macros/mp-neuralnetwork
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mp-neuralnetwork.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/mp-neuralnetwork.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This MetaPost package allows to draw artificial neural networks. It is
based on the METAOBJ package which provides many tools to draw and
arrange nodes. This package is in beta version -- do not hesitate to
report bugs, as well as requests for improvement.

